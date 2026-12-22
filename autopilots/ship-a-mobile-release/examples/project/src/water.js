function nextWatering(lastIso, everyDays) {
  const d = new Date(lastIso);
  d.setUTCDate(d.getUTCDate() + everyDays);
  return d.toISOString().slice(0, 10);
}
module.exports = { nextWatering };
