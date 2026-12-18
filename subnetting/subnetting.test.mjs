import assert from 'node:assert/strict';
import { isIPv4, isIPv6 } from 'node:net';
import test from 'node:test';
import { buildBank, gradeCase } from './subnetting.mjs';

const bank = buildBank();
const byId = id => bank.find(row => row.id === id);
const expectedFields = id => gradeCase(byId(id), {}).fields;
const key = id => Object.fromEntries(expectedFields(id).map(f => [f.key, f.expected]));

test('builds 500 distinct deterministic exercises balanced by family and skill', () => {
  assert.equal(bank.length, 500);
  assert.equal(new Set(bank.map(x => x.id)).size, 500);
  assert.equal(new Set(bank.map(x => x.prompt)).size, 500);
  assert.deepEqual(bank, buildBank());
  for (const family of ['IPv4', 'IPv6']) {
    const rows = bank.filter(x => x.family === family);
    assert.equal(rows.length, 250);
    const skills = new Set(rows.map(x => x.kind));
    assert.equal(skills.size, 5);
    for (const kind of skills) assert.equal(rows.filter(x => x.kind === kind).length, 50);
  }
});

test('public exercises do not include answer values or share mutable field definitions', () => {
  const exercise = buildBank()[0];
  const fields = exercise.fields;
  assert.deepEqual(Object.keys(exercise).sort(), ['explanation', 'family', 'fields', 'hint', 'id', 'kind', 'prompt']);
  for (const f of fields) assert.deepEqual(Object.keys(f).sort(), ['key', 'label', 'placeholder']);
  exercise.fields[0].label = 'Changed';
  assert.notEqual(buildBank()[0].fields[0].label, 'Changed');
});

test('grades exact IPv4 sample boundaries, allocation, VLSM, and host requirements', () => {
  assert.deepEqual(key('ipv4-subnet-details-01'), {
    network: '10.1.20.0', broadcast: '10.1.20.127', first: '10.1.20.1', last: '10.1.20.126',
  });
  assert.deepEqual(key('ipv4-subnet-details-06'), {
    network: '10.6.20.20', broadcast: '10.6.20.23', first: '10.6.20.21', last: '10.6.20.22',
  });
  assert.deepEqual(key('ipv4-prefix-sizing-50'), { prefix: '/23', usable: '510' });
  assert.deepEqual(key('ipv4-vlsm-01'), {
    lan0: '10.1.20.0/25', lan1: '10.1.20.128/26', lan2: '10.1.20.192/28',
  });
  assert.deepEqual(key('ipv4-subnet-allocation-01'), { block: '172.16.1.0/24', broadcast: '172.16.1.255' });
  assert.deepEqual(key('ipv4-compare-host-prefixes-01'), { a: '192.168.20.0/28', b: '192.168.20.16/28' });
});

test('grades exact IPv6 mask, /64 allocation, range count, size, and nonaligned subprefix examples', () => {
  assert.deepEqual(key('ipv6-network-prefix-01'), { network: '2001:db8:101:8000::/49' });
  assert.deepEqual(key('ipv6-lan-allocation-01'), { lan: '2001:db8:101:11::/64', gateway: '2001:db8:101:11::1' });
  assert.deepEqual(key('ipv6-prefix-count-01'), { subnets: '16', hostBits: '76' });
  assert.deepEqual(key('ipv6-prefix-sizing-01'), { prefix: '/62', capacity: '4' });
  assert.deepEqual(key('ipv6-subprefix-allocation-01'), { subnet: '2001:db8:101:8::/61' });
  assert.deepEqual(key('ipv6-subprefix-allocation-03'), { subnet: '2001:db8:103:96::/63' });
});

test('accepts equivalent IPv6 notation and harmless numeric formatting', () => {
  const q = byId('ipv6-lan-allocation-01');
  assert.equal(gradeCase(q, {
    lan: ' 2001:0DB8:0101:0011:0:0:0:0000/64 ',
    gateway: '2001:DB8:101:11:0:0::1',
  }).correct, true);
  assert.equal(gradeCase(q, { lan: '2001:db8:101:11::/64', gateway: '2001:db8:101:11::0.0.0.1' }).correct, true);
  assert.equal(gradeCase(byId('ipv4-prefix-sizing-01'), { prefix: 29, usable: ' 006 ' }).correct, true);
});

test('flags partial results and rejects malformed addresses, host bits in a prefix, and unsupported types', () => {
  const q = byId('ipv6-lan-allocation-01');
  const partial = gradeCase(q, { lan: '2001:db8:101:11::/64' });
  assert.equal(partial.correct, false);
  assert.deepEqual(partial.fields.map(x => x.correct), [true, false]);
  for (const lan of ['2001:db8:101:11::1/64', '2001::db8::11/64', '2001:db8:101:11::/65', '2001:db8:101:11::/129', '2001:db8:101:11::%eth0/64', '2001:db8:101:11::/64abc', {}]) {
    assert.equal(gradeCase(q, { ...key(q.id), lan }).fields[0].correct, false);
  }
  const v4 = byId('ipv4-subnet-details-01');
  for (const network of ['010.1.20.0', '10.1.20.256', '10.1.20.0/25', '10.1.20.0 extra', false]) {
    assert.equal(gradeCase(v4, { ...key(v4.id), network }).fields[0].correct, false);
  }
  const size = byId('ipv4-prefix-sizing-01');
  for (const usable of ['6.0', '6e0', '6 hosts', -6, Infinity, true]) {
    assert.equal(gradeCase(size, { prefix: '/29', usable }).fields[1].correct, false);
  }
  assert.deepEqual(gradeCase({ id: 'unknown', fields: [] }, {}), { correct: false, fields: [] });
  assert.equal(gradeCase(q, null).correct, false);
});

test('every generated key is valid and its exact values pass grading', () => {
  for (const q of bank) {
    const options = key(q.id);
    assert.equal(Object.keys(options).length, q.fields.length, q.id);
    assert.equal(gradeCase(q, options).correct, true, q.id);
    for (const value of Object.values(options)) {
      const [address, cidr] = value.split('/');
      if (address.includes(':')) {
        assert.ok(isIPv6(address), q.id);
        assert.ok(address.startsWith('2001:db8:'), q.id);
        if (cidr) assert.ok(Number(cidr) >= 48 && Number(cidr) <= 64, q.id);
      } else if (address.includes('.')) {
        assert.ok(isIPv4(address), q.id);
        assert.ok(/^(10\.|172\.(1[6-9]|2\d|3[01])\.|192\.168\.)/.test(address), q.id);
      }
    }
  }
});

test('every exercise has worked steps that are returned only by grading', () => {
  for (const q of bank) {
    assert.equal(Object.hasOwn(q, 'solution'), false, q.id);
    const steps = gradeCase(q, {}).solution;
    assert.ok(steps.length >= 3, q.id);
    assert.ok(steps.every(step => typeof step === 'string' && step.length > 10), q.id);
    steps[0] = 'Changed';
    assert.notEqual(gradeCase(q, {}).solution[0], 'Changed', q.id);
  }
  const sample = gradeCase(byId('ipv4-subnet-details-06'), {}).solution.join(' ');
  assert.match(sample, /10\.6\.20\.20/);
  assert.match(sample, /10\.6\.20\.23/);
  assert.match(sample, /10\.6\.20\.21 through 10\.6\.20\.22/);
});
