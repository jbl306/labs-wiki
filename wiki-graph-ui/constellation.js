// Arrange communities on a golden-angle spiral. Retain the server layout
// within each community, compressing outliers so a single distant page
// doesn't hide its neighbors. Positions stay fixed during search and filtering.
export function layoutCommunities(nodes) {
  const groups = new Map();
  const positions = new Map();
  for (const node of nodes) {
    if (!groups.has(node.community)) groups.set(node.community, []);
    groups.get(node.community).push(node);
  }
  const ordered = [...groups.values()].sort((a, b) => b.length - a.length);
  const angle = Math.PI * (3 - Math.sqrt(5));
  let area = 0;
  for (const [index, group] of ordered.entries()) {
    const spread = Math.sqrt(group.length);
    const distance = index ? Math.sqrt(area + group.length / 2) * 17 : 0;
    const cx = distance * Math.cos(index * angle + 0.9);
    const cy = distance * Math.sin(index * angle + 0.9);
    area += group.length;

    // A missing coordinate must not force a full simulation on the phone.
    // Keep known positions, and distribute unplaced pages around the center.
    const placed = group.filter(n => Number.isFinite(n.x) && Number.isFinite(n.y));
    const count = placed.length || 1;
    function normalize(axis) {
      const mean = placed.reduce((sum, node) => sum + node[axis], 0) / count;
      const variance = placed.reduce((sum, node) => sum + (node[axis] - mean) ** 2, 0) / count;
      const scale = Math.sqrt(variance) || 1;
      return value => 8 * spread * Math.asinh((value - mean) / scale);
    }
    const dx = normalize("x"), dy = normalize("y");
    let missing = 0;
    for (const node of group) {
      if (Number.isFinite(node.x) && Number.isFinite(node.y)) {
        positions.set(node, [cx + dx(node.x), cy + dy(node.y)]);
      } else {
        const radius = 12 * Math.sqrt(++missing);
        positions.set(node, [cx + radius * Math.cos(missing * angle), cy + radius * Math.sin(missing * angle)]);
      }
    }
  }

  // Always start from the same coordinates, even after several rotations.
  return function project(aspect) {
    const stretch = Math.min(2.3, Math.max(0.5, aspect));
    for (const [node, [x, y]] of positions) {
      node.x = x * stretch;
      node.y = y;
    }
  };
}
