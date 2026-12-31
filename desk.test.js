const {test} = require("node:test");
const assert = require("node:assert/strict");
const {calculate, format} = require("./desk");

test("same-token costs and fee shortfall use exact micro-units", () => {
  const r = calculate("20.00", "20", "0.080001", "0");
  assert.equal(format(r.total), "20.080001");
  assert.equal(r.remaining, -80001n);
  assert.equal(calculate("0.1", "0.3", "0.2", "0").remaining, 0n);
});
test("full, partial and absent subsidies never invent a negative fee", () => {
  assert.equal(format(calculate("20", "20.35", "1", "0.65").total), "20.35");
  assert.equal(format(calculate("20", "20", "1", "1").net), "0.00");
  assert.equal(calculate("20", "20", "1", "0").remaining, -1000000n);
  assert.throws(() => calculate("20", "20", "0.35", "0.65"), /deduction exceeds/);
});
test("reject malformed, zero, negative and over-precision transfers", () => {
  for (const amount of ["", "0", "-1", "3e2", "0.0000001", "1,000", "17."]) {
    assert.throws(() => calculate(amount, "20", "0", "0"));
  }
});
