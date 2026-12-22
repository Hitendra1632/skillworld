function totalDistanceKm(walks) {
  let total = 0;
  for (let i = 0; i < walks.length; i++) {
    total += walks[i].km;
  }
  return total;
}
module.exports = { totalDistanceKm };
