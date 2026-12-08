// @ts-check
/* RS-18: index.html = Guest List, gp-nnnn.html = the profile of one guest (one small page each, so a click opens at once).
   This head script only repairs old links: the list page opened with #GP-nnnn goes to that guest's page. */
(() => {
  const m = /^#GP-(\d+)$/.exec(location.hash);
  if (m) location.replace('gp-' + m[1] + '.html');
})();
