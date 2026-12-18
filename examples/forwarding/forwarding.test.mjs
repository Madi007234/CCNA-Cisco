import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { compileRoutes, lookup, parseIPv4 } from './forwarding.mjs'

const sample = JSON.parse(readFileSync(new URL('./routes.json', import.meta.url), 'utf8'))
const routes = compileRoutes(sample)

test('longest prefix wins regardless of input order', () => {
  const reversed = compileRoutes([...sample].reverse())
  for (const [address, via] of [['192.0.2.200', 'test-host'], ['192.0.2.128', 'lab-vlan'], ['192.0.2.127', 'campus']]) {
    assert.equal(lookup(routes, address).via, via)
    assert.deepEqual(lookup(routes, address), lookup(reversed, address))
  }
})

test('default and unreachable cases are distinct', () => {
  assert.deepEqual(lookup(routes, '203.0.113.1'), { prefix: '0.0.0.0/0', via: 'wan0' })
  assert.deepEqual(lookup(routes, '255.255.255.255'), { prefix: '0.0.0.0/0', via: 'wan0' })
  assert.equal(lookup(compileRoutes(sample.slice(1)), '203.0.113.1'), null)
})

test('rejects ambiguous or non-canonical route entries', () => {
  assert.throws(() => compileRoutes([{ prefix: '192.0.2.1/24', via: 'a' }]), /Host bits/)
  assert.throws(() => compileRoutes([{ prefix: '192.0.2.0/33', via: 'a' }]), /CIDR/)
  assert.throws(() => compileRoutes([sample[0], sample[0]]), /Duplicate/)
})

test('uses unsigned IPv4 endpoints and rejects malformed addresses', () => {
  assert.equal(parseIPv4('0.0.0.0'), 0)
  assert.equal(parseIPv4('255.255.255.255'), 4294967295)
  for (const value of ['192.168.1.256', '192.168.1', '010.0.0.1', ' 1.2.3.4']) {
    assert.throws(() => parseIPv4(value), /Invalid IPv4/)
  }
})
