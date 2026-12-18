// All addresses are simulated. IPv4 uses private space and IPv6 uses 2001:db8::/32.
const bank = [];
const keys = new Map();
const solutions = new Map();

function field(key, label, type, expected) {
  const placeholder = {
    ipv4: '192.168.1.1',
    ipv4Prefix: '192.168.1.0/24',
    ipv6: '2001:db8::1',
    ipv6Prefix: '2001:db8::/64',
    prefixLength: '/26',
    integer: '64',
  }[type];
  return { key, label, placeholder, type, expected: String(expected) };
}

function add(family, kind, index, prompt, fields, hint, explanation, steps) {
  const id = `${family.toLowerCase()}-${kind}-${String(index + 1).padStart(2, '0')}`;
  keys.set(id, fields);
  solutions.set(id, steps);
  bank.push({ id, family, kind, prompt, fields: fields.map(({ key, label, placeholder }) => ({ key, label, placeholder })), hint, explanation });
}

function v4(n) {
  return [24, 16, 8, 0].map(shift => (n >>> shift) & 255).join('.');
}
function readV4(s) {
  const parts = s.split('.');
  if (parts.length !== 4 || parts.some(x => !/^(0|[1-9]\d{0,2})$/.test(x) || Number(x) > 255)) return null;
  return parts.reduce((n, x) => n * 256 + Number(x), 0);
}
function v4Mask(prefix) {
  return 2 ** 32 - 2 ** (32 - prefix);
}
function v4Network(ip, prefix) {
  const size = 2 ** (32 - prefix);
  return Math.floor(ip / size) * size;
}
function v6(n) {
  const groups = Array.from({ length: 8 }, (_, i) => ((n >> BigInt((7 - i) * 16)) & 65535n).toString(16));
  let bestStart = -1, bestLength = 1;
  for (let i = 0; i < 8;) {
    if (groups[i] !== '0') { i++; continue; }
    let j = i + 1;
    while (j < 8 && groups[j] === '0') j++;
    if (j - i > bestLength) { bestStart = i; bestLength = j - i; }
    i = j;
  }
  if (bestStart < 0) return groups.join(':');
  return groups.slice(0, bestStart).join(':') + '::' + groups.slice(bestStart + bestLength).join(':');
}
function readV6(s) {
  if (!s || s.includes('%') || s.split('::').length > 2) return null;
  if (s.includes('.')) {
    const lastColon = s.lastIndexOf(':');
    if (lastColon < 0) return null;
    const ip = readV4(s.slice(lastColon + 1));
    if (ip === null) return null;
    s = s.slice(0, lastColon + 1) + (ip >>> 16).toString(16) + ':' + (ip & 65535).toString(16);
  }
  const compressed = s.includes('::');
  const [a, b] = compressed ? s.split('::') : [s, ''];
  const left = a ? a.split(':') : [];
  const right = b ? b.split(':') : [];
  const explicit = left.length + right.length;
  if ((compressed ? explicit >= 8 : explicit !== 8) ||
      [...left, ...right].some(x => !/^[0-9a-f]{1,4}$/i.test(x))) return null;
  const groups = compressed ? [...left, ...Array(8 - explicit).fill('0'), ...right] : left;
  return groups.reduce((n, x) => (n << 16n) + BigInt('0x' + x), 0n);
}
function v6Network(ip, prefix) {
  const shift = BigInt(128 - prefix);
  return ip >> shift << shift;
}
function readPrefix(s, max, readAddress) {
  const parts = s.split('/');
  if (parts.length !== 2 || !/^\d{1,3}$/.test(parts[1]) || Number(parts[1]) > max) return null;
  const ip = readAddress(parts[0]);
  return ip === null ? null : { ip, length: Number(parts[1]) };
}

for (let i = 0; i < 50; i++) {
  const base = readV4(`10.${i + 1}.20.0`);
  const prefix = 25 + i % 6;
  const size = 2 ** (32 - prefix);
  const offset = (i % (256 / size)) * size;
  const host = base + offset + 1 + (i % (size - 2));
  const network = base + offset;
  add('IPv4', 'subnet-details', i,
    `A device in campus block ${i + 1} has address ${v4(host)}/${prefix}. Find its IPv4 subnet details.`,
    [field('network', 'Network address', 'ipv4', v4(network)), field('broadcast', 'Broadcast address', 'ipv4', v4(network + size - 1)),
     field('first', 'First usable address', 'ipv4', v4(network + 1)), field('last', 'Last usable address', 'ipv4', v4(network + size - 2))],
    'Compute the block size from the host bits. Network boundaries are multiples of that size.',
    `A /${prefix} has blocks of ${size} addresses. The block starts at ${v4(network)} and ends at ${v4(network + size - 1)}. Exclude those endpoints for usable host addresses.`,
    [
      `Subtract the prefix from 32: 32 - ${prefix} = ${32 - prefix} host bits.`,
      `Compute the block size: 2^${32 - prefix} = ${size}. The last octet of the host is ${host % 256}, so round down to ${Math.floor((host % 256) / size)} × ${size} = ${network % 256}.`,
      `The network is ${v4(network)}. Add ${size - 1} to get broadcast ${v4(network + size - 1)}.`,
      `Skip both endpoints. The usable range is ${v4(network + 1)} through ${v4(network + size - 2)}.`
    ]);

  const hosts = 5 + i * 9;
  const bits = Math.ceil(Math.log2(hosts + 2));
  add('IPv4', 'prefix-sizing', i,
    `A campus VLAN needs ${hosts} usable IPv4 addresses, including its gateway. What is the smallest ordinary subnet that fits?`,
    [field('prefix', 'Smallest subnet prefix length', 'prefixLength', '/' + (32 - bits)), field('usable', 'Usable addresses in that subnet', 'integer', 2 ** bits - 2)],
    'Find the next power of two that can fit the host requirement plus the network and broadcast addresses.',
    `Reserve two addresses. ${bits} host bits give ${2 ** bits - 2} usable addresses, so the most specific prefix that fits is /${32 - bits}.`,
    [
      `Add the reserved endpoints: ${hosts} + 2 = ${hosts + 2} addresses.`,
      `The next power of two is ${2 ** bits}, so use ${bits} host bits.`,
      `Compute the prefix as 32 - ${bits} = ${32 - bits}. The block has ${2 ** bits} - 2 = ${2 ** bits - 2} usable addresses.`
    ]);

  const needs = [67 + i, 35 + i % 20, 8 + i % 16];
  const prefixes = needs.map(n => 32 - Math.ceil(Math.log2(n + 2)));
  const starts = [base, base + 2 ** (32 - prefixes[0]), base + 2 ** (32 - prefixes[0]) + 2 ** (32 - prefixes[1])];
  add('IPv4', 'vlsm', i,
    `Allocate LANs A, B, and C from ${v4(base)}/24. They need ${needs.join(', ')} usable addresses respectively, including gateways. Start at the lowest address and allocate largest first, with the tightest fit for each.`,
    prefixes.map((p, j) => field('lan' + j, 'LAN ' + 'ABC'[j] + ' prefix', 'ipv4Prefix', v4(starts[j]) + '/' + p)),
    'Each LAN must start on a boundary for the block size it needs. Use complete CIDR notation.',
    `Use /${prefixes[0]}, /${prefixes[1]}, and /${prefixes[2]} blocks in order. The next LAN starts after the previous block ends.`,
    [
      `Allocate largest to smallest: A needs ${needs[0]}, B needs ${needs[1]}, and C needs ${needs[2]} usable addresses.`,
      `For each LAN add 2, then round up to a power of two. The block sizes are ${prefixes.map(p => 2 ** (32 - p)).join(', ')}.`,
      `Start at ${v4(base)} and advance by each allocated block size before placing the next one: A ${v4(starts[0])}/${prefixes[0]}, B ${v4(starts[1])}/${prefixes[1]}, C ${v4(starts[2])}/${prefixes[2]}.`
    ]);

  const parent = readV4(`172.${16 + i % 16}.${2 * i}.0`);
  const child = 24 + i % 5;
  const childSize = 2 ** (32 - child);
  const nth = 2 + i % Math.min(13, 2 ** (child - 23) - 1);
  const result = parent + (nth - 1) * childSize;
  add('IPv4', 'subnet-allocation', i,
    `Split ${v4(parent)}/23 into /${child} blocks in ascending address order. The lowest block is number 1. Give block number ${nth} and its broadcast address.`,
    [field('block', 'Requested block prefix', 'ipv4Prefix', v4(result) + '/' + child), field('broadcast', 'Broadcast address of the block', 'ipv4', v4(result + childSize - 1))],
    'Use the zero-based offset (block number minus 1) times the number of addresses per block.',
    `Each block has ${childSize} addresses. Advance ${nth - 1} blocks from the base, then add ${childSize - 1} to get the broadcast address.`,
    [
      `A /${child} has 2^${32 - child} = ${childSize} addresses.`,
      `Block ${nth} has zero-based index ${nth - 1}, so move ${nth - 1} × ${childSize} = ${(nth - 1) * childSize} addresses from ${v4(parent)} to ${v4(result)}.`,
      `The prefix is ${v4(result)}/${child}. Add ${childSize - 1} to get broadcast ${v4(result + childSize - 1)}.`
    ]);

  const sampleBase = readV4(`192.168.${i + 20}.0`);
  const localBits = 4 + i % 4;
  const localPrefix = 32 - localBits;
  const localSize = 2 ** localBits;
  const first = sampleBase + 1 + i % (localSize - 2);
  const second = sampleBase + (i % 2 ? 0 : localSize) + 2 + i % (localSize - 3);
  add('IPv4', 'compare-host-prefixes', i,
    `Host A is ${v4(first)}/${localPrefix} and host B is ${v4(second)}/${localPrefix}. Find each host's network prefix so you can tell whether the peers are on the same subnet.`,
    [field('a', 'Host A network prefix', 'ipv4Prefix', v4(v4Network(first, localPrefix)) + '/' + localPrefix),
     field('b', 'Host B network prefix', 'ipv4Prefix', v4(v4Network(second, localPrefix)) + '/' + localPrefix)],
    'Apply the same prefix length separately to both host addresses.',
    `The subnet block size is ${localSize}. Rounding each host down to its block boundary ${i % 2 ? 'gives the same network for both hosts' : 'shows that the hosts are on different networks'}.`,
    [
      `A /${localPrefix} has ${localBits} host bits and a block size of ${localSize}.`,
      `Round A down to ${v4(v4Network(first, localPrefix))}/${localPrefix}. Round B down to ${v4(v4Network(second, localPrefix))}/${localPrefix}.`,
      `The two network prefixes are ${i % 2 ? 'equal, so the hosts are in the same subnet' : 'different, so the hosts are in different subnets'}.`
    ]);

  const site = BigInt(i + 0x101);
  const root = 0x20010db8n << 96n | site << 80n;
  const subnetLength = 49 + i % 16;
  const interfaceId = (BigInt(0x9321 + i * 29) << 64n) | BigInt(0x100 + i * 23);
  const ip = root | interfaceId;
  add('IPv6', 'network-prefix', i,
    `A lab router has interface address ${v6(ip)}/${subnetLength}. What is the network prefix?`,
    [field('network', 'Network prefix', 'ipv6Prefix', v6(v6Network(ip, subnetLength)) + '/' + subnetLength)],
    'Keep only the prefix bits. If the prefix length is not a multiple of 16, mask part of the affected hextet.',
    `Keep the first ${subnetLength} bits and set all remaining bits to zero. The result remains /${subnetLength}.`,
    [
      `The first 48 bits cover the first three hextets. A /${subnetLength} keeps ${subnetLength - 48} more bits of the fourth hextet.`,
      `The fourth hextet is ${((ip >> 64n) & 65535n).toString(16)}. Keep the leftmost ${subnetLength - 48} bits and set the remaining bits of that hextet to zero: ${((v6Network(ip, subnetLength) >> 64n) & 65535n).toString(16)}.`,
      `Clear the last four hextets. The result is ${v6(v6Network(ip, subnetLength))}/${subnetLength}.`
    ]);

  const subnetNumber = (i * 23 + 17) % 65536;
  const segment = root | BigInt(subnetNumber) << 64n;
  add('IPv6', 'lan-allocation', i,
    `A campus receives ${v6(root)}/48. Number its /64 LANs from 0 in ascending order. Give the prefix for LAN ${subnetNumber} (decimal) and its gateway, using host identifier 1.`,
    [field('lan', 'LAN prefix', 'ipv6Prefix', v6(segment) + '/64'), field('gateway', 'Gateway address without a prefix length', 'ipv6', v6(segment + 1n))],
    'Convert the LAN number to hexadecimal and put it in the fourth hextet.',
    `The /48 fixes three hextets. LAN ${subnetNumber} is hextet ${subnetNumber.toString(16)}, giving ${v6(segment)}/64. Add one to the interface ID for the gateway.`,
    [
      `A /48 fixes three hextets. A /64 fixes four, so the fourth hextet holds the subnet index.`,
      `Convert ${subnetNumber} decimal to ${subnetNumber.toString(16)} hexadecimal. Put it in the fourth hextet to get ${v6(segment)}/64.`,
      `Set the interface ID to 1. The gateway is ${v6(segment + 1n)}.`
    ]);

  const child6 = 52 + i % 13;
  const expected = 1n << BigInt(child6 - 48);
  add('IPv6', 'prefix-count', i,
    `A training site plans to split ${v6(root)}/48 into equal /${child6} prefixes. How many prefixes will it have and how many bits remain per address outside each prefix?`,
    [field('subnets', 'Number of child prefixes', 'integer', expected), field('hostBits', 'Bits outside the child prefix', 'integer', 128 - child6)],
    'The difference between prefix lengths gives the number of subnet bits. An IPv6 address has 128 bits.',
    `There are ${child6 - 48} additional prefix bits, providing ${expected} child prefixes. Each leaves ${128 - child6} bits outside the prefix.`,
    [
      `The child prefix is ${child6 - 48} bits longer: ${child6} - 48 = ${child6 - 48}.`,
      `There are 2^${child6 - 48} = ${expected} equal child prefixes.`,
      `The length outside each prefix is 128 - ${child6} = ${128 - child6} bits.`
    ]);

  const required = 3 + i * 7;
  const extra = Math.ceil(Math.log2(required));
  add('IPv6', 'prefix-sizing', i,
    `Within its assigned ${v6(root)}/48, a campus wants one contiguous block with room for at least ${required} separate /64 LANs. What is the most specific prefix length that fits, and how many /64s would it hold?`,
    [field('prefix', 'Most specific parent prefix length', 'prefixLength', '/' + (64 - extra)), field('capacity', 'Number of /64s in that block', 'integer', 2 ** extra)],
    'Round the LAN requirement up to a power of two, then subtract the required bits from 64.',
    `The next power of two is ${2 ** extra}. Use ${extra} bits to distinguish the /64s, so the parent prefix is /${64 - extra}.`,
    [
      `Round ${required} LANs up to the next power of two: ${2 ** extra}.`,
      `That requires ${extra} bits to identify the /64 children.`,
      `The parent length is 64 - ${extra} = ${64 - extra}, so /${64 - extra} contains ${2 ** extra} different /64s.`
    ]);

  const parentLength = 56 + i % 4;
  const allocationLength = 61 + i % 4;
  const stride = 1n << BigInt(128 - allocationLength);
  const allocations = 2 ** (allocationLength - parentLength);
  const position = 2 + (i * 5) % (allocations - 1);
  const parent6 = root | BigInt((i % (2 ** (parentLength - 48))) * 2 ** (64 - parentLength)) << 64n;
  const allocation = parent6 + BigInt(position - 1) * stride;
  add('IPv6', 'subprefix-allocation', i,
    `Split ${v6(parent6)}/${parentLength} into /${allocationLength} prefixes in ascending order. The lowest prefix is number 1. What is prefix number ${position}?`,
    [field('subnet', 'Requested IPv6 prefix', 'ipv6Prefix', v6(allocation) + '/' + allocationLength)],
    'Move by one child prefix for each position after the first. Hexadecimal place values help when the boundary lies inside the fourth hextet.',
    `Advance ${position - 1} times by 2^${128 - allocationLength} addresses from the parent base. Prefix number ${position} is ${v6(allocation)}/${allocationLength}.`,
    [
      `Each /${allocationLength} starts a new block every 2^${128 - allocationLength} addresses.`,
      `Prefix number ${position} has zero-based index ${position - 1}. Add the size of ${position - 1} child blocks to ${v6(parent6)}.`,
      `The new boundary is ${v6(allocation)}. Keep the child length and write ${v6(allocation)}/${allocationLength}.`
    ]);
}

export function buildBank() {
  return bank.map(q => ({ ...q, fields: q.fields.map(f => ({ ...f })) }));
}

function matches(input, expected, type) {
  if (typeof input !== 'string' && typeof input !== 'number' && typeof input !== 'bigint') return false;
  const s = String(input).trim();
  if (!s || s.length > 100) return false;
  if (type === 'integer') return /^\d+$/.test(s) && BigInt(s) === BigInt(expected);
  if (type === 'prefixLength') return /^\/?\d{1,3}$/.test(s) && Number(s.replace('/', '')) === Number(expected.slice(1));
  if (type === 'ipv4') return readV4(s) !== null && readV4(s) === readV4(expected);
  if (type === 'ipv6') return readV6(s) !== null && readV6(s) === readV6(expected);
  const [max, parser] = type === 'ipv4Prefix' ? [32, readV4] : [128, readV6];
  const actual = readPrefix(s, max, parser);
  const correct = readPrefix(expected, max, parser);
  return actual !== null && correct !== null && actual.ip === correct.ip && actual.length === correct.length;
}

export function gradeCase(caseData, answers = {}) {
  // Resolve by generated ID, not by an answer key supplied by the caller.
  const key = keys.get(caseData?.id);
  if (!key) return { correct: false, fields: [] };
  const record = answers && typeof answers === 'object' && !Array.isArray(answers) ? answers : {};
  const fields = key.map(f => ({
    key: f.key, label: f.label,
    correct: matches(Object.hasOwn(record, f.key) ? record[f.key] : null, f.expected, f.type),
    expected: f.expected,
  }));
  return { correct: fields.every(f => f.correct), fields, solution: [...solutions.get(caseData.id)] };
}
