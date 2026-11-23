#!/usr/bin/env node
'use strict';

const fs = require('node:fs');
const path = require('node:path');
const { randomUUID, createHash } = require('node:crypto');
const { parseArgs } = require('node:util');

const phase = __dirname;
const runRoot = path.resolve(phase, '../../tmp');
const section = /^X0[1-6]$/;
const sources = new Set(['computer-use', 'human-direct', 'machine']);
const sha256 = (bytes) => createHash('sha256').update(bytes).digest('hex');
const nonblank = (value) => typeof value === 'string' && value.trim() !== '';

function requireThat(condition, message) {
  if (!condition) throw new Error(message);
}

function readJson(filename) {
  const bytes = fs.readFileSync(filename);
  return { value: JSON.parse(bytes.toString('utf8').replace(/^\uFEFF/, '')), sha256: sha256(bytes) };
}

function readSection(manual) {
  const rows = manual.cases
    .filter((item) => section.test(item.id))
    .flatMap((item) => item.subrows)
    .filter((row) => row.entry === 'production-exe' && !row.superseded_by);
  requireThat(rows.length === 20 && new Set(rows.map((row) => row.card)).size === 20,
    '台帳の区分Cが一意な20行ではありません。');
  return rows;
}

function plainPath(filename, directory = false) {
  const stat = fs.lstatSync(filename);
  requireThat(!stat.isSymbolicLink() && (directory ? stat.isDirectory() : stat.isFile()),
    '通常のファイルまたはディレクトリが必要です: ' + filename);
  requireThat(path.relative(filename, fs.realpathSync(filename)) === '',
    'リンクを解決するとパスが変わります: ' + filename);
  return filename;
}

function newPacket(manual, row, run) {
  const runId = path.basename(run).match(/^release-uat-([a-f0-9]{32})$/)?.[1];
  requireThat(runId && path.relative(runRoot, path.dirname(run)) === '',
    '.planning/tmp 直下の隔離 run を指定してください。');
  plainPath(run, true);
  const manifest = readJson(plainPath(path.join(run, 'manifest.json')));
  const info = manifest.value;
  const target = manual.value.target;
  requireThat(info.run_id === runId && path.relative(run, info.run) === '' &&
    path.relative(path.join(run, 'dist'), info.copy) === '' &&
    info.case === row.card.split('@')[0].replace('/', '.') &&
    info.entry === 'production-exe' && info.evidence_kind === 'production-exe' &&
    info.role === target.role && info.source.version === target.version &&
    info.source.exe_sha256 === target.exe_sha256 && info.source.tree_sha256 === target.tree_sha256 &&
    info.source.report_run_id === target.final_run_id, 'run の行・来歴が台帳と一致しません。');

  const evidence = plainPath(path.join(run, 'evidence'), true);
  const input = readJson(plainPath(path.join(evidence, 'section-c-input.json')));
  const { run_id: inputRun, card, observations, notes = '' } = input.value;
  requireThat(inputRun === runId && card === row.card && Array.isArray(observations) &&
    typeof notes === 'string' && (observations.length > 0 || nonblank(notes)), '入力の行・run ID・観察を確認してください。');
  const fields = new Set(row.required_observations);
  const records = observations.map((observation) => {
    const { field, source, observed_at: observedAt, original, artifact, source_ref: sourceRef } = observation;
    requireThat(fields.has(field) && sources.has(source) && nonblank(original) &&
      typeof observedAt === 'string' &&
      /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$/.test(observedAt) &&
      Number.isFinite(Date.parse(observedAt)), '観察項目・情報源・時刻・原文を確認してください: ' + field);
    requireThat(source !== 'human-direct' || nonblank(sourceRef), '利用者の直接回答には参照が必要です。');
    const record = { field, source, observed_at: observedAt, original };
    if (nonblank(sourceRef)) record.source_ref = sourceRef;
    if (source === 'machine') {
      requireThat(typeof artifact === 'string' && /^[a-zA-Z0-9_-][a-zA-Z0-9_.-]*\.(json|jsonl|txt)$/i.test(artifact) &&
        !['section-c-input.json', 'section-c-observations.json'].includes(artifact.toLowerCase()),
        '機械観察には evidence 直下の元記録ファイルが必要です。');
      const bytes = fs.readFileSync(plainPath(path.join(evidence, artifact)));
      requireThat(bytes.length > 0, '機械観察の元記録が空です: ' + artifact);
      record.artifact = { file: artifact, sha256: sha256(bytes) };
    }
    return record;
  });

  const output = path.join(evidence, 'section-c-observations.json');
  return {
    output,
    packet: {
      schema: 'pagefolio-section-c-supplemental-v1',
      run_id: runId,
      card,
      target,
      source_sha256: { manual: manual.sha256, manifest: manifest.sha256, input: input.sha256 },
      observations: records,
      fields_without_observation: [...fields].filter((field) => !records.some((record) => record.field === field)),
      notes,
    },
  };
}

function writeOnce(filename, packet) {
  const temporary = filename + '.' + randomUUID() + '.tmp';
  const fd = fs.openSync(temporary, 'wx');
  try {
    try {
      fs.writeFileSync(fd, JSON.stringify(packet, null, 2) + '\n');
    } finally {
      fs.closeSync(fd);
    }
    fs.linkSync(temporary, filename);
  } finally {
    fs.unlinkSync(temporary);
  }
}

function main() {
  const { values: opts } = parseArgs({
    options: {
      list: { type: 'boolean' },
      row: { type: 'string' },
      run: { type: 'string' },
      'dry-run': { type: 'boolean' },
      write: { type: 'boolean' },
    },
  });
  const manual = readJson(path.join(phase, '06-MANUAL-EVIDENCE.json'));
  const rows = readSection(manual.value);
  if (opts.list && Object.keys(opts).length === 1) {
    process.stdout.write(JSON.stringify(rows.map(({ card, required_observations }) =>
      ({ card, required_observations })), null, 2) + '\n');
    return;
  }
  requireThat(opts.row && opts.run && !opts.list && Boolean(opts['dry-run']) !== Boolean(opts.write),
    '--list または --row <カードID> --run <隔離run> --dry-run|--write を指定してください。');
  const row = rows.find(({ card }) => card === opts.row);
  requireThat(row, '区分CのカードIDが必要です。');
  const { output, packet } = newPacket(manual, row, path.resolve(opts.run));
  if (opts.write) writeOnce(output, packet);
  process.stdout.write(JSON.stringify({
    mode: opts.write ? 'write' : 'dry-run',
    output,
    recorded_observations: packet.observations.length,
    fields_without_observation: packet.fields_without_observation,
  }, null, 2) + '\n');
}

try {
  main();
} catch (error) {
  process.stderr.write((error.code === 'EEXIST' ? '記録済みの出力は上書きできません。' : error.message) + '\n');
  process.exitCode = 1;
}
