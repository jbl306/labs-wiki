// A static dust lane under both renderers. Paint the clouds at low resolution
// once, independently of camera motion. Only the pinpoints need device pixels.
export function paintSky(canvas) {
  const ctx = canvas.getContext("2d");
  let seed = 71;
  function random() {
    seed = (Math.imul(1664525, seed) + 1013904223) >>> 0;
    return seed / 4294967296;
  }

  const clouds = document.createElement("canvas");
  const w = clouds.width = 720, h = clouds.height = 480;
  const dust = clouds.getContext("2d");
  const grain = document.createElement("canvas");
  const texture = grain.getContext("2d");
  // Layer successively finer noise. The brighter ridges form the cloud edges.
  for (let size = 8; size <= 512; size *= 2) {
    grain.width = grain.height = size;
    const noise = texture.createImageData(size, size);
    for (let i = 0; i < noise.data.length; i += 4) {
      noise.data[i] = random() * 255;
      noise.data[i + 3] = 255;
    }
    texture.putImageData(noise, 0, 0);
    dust.globalAlpha = (8 / size) ** 0.48;
    dust.drawImage(grain, 0, 0, w, h);
  }
  const sky = dust.getImageData(0, 0, w, h);
  for (let y = 0; y < h; y++) {
    for (let x = 0; x < w; x++) {
      const i = (y * w + x) * 4;
      const u = x / w, v = y / h;
      const noise = (sky.data[i] - 128) / 64;
      const band = v + 0.76 * u - 0.93 + 0.08 * Math.sin(u * 8) + noise * 0.09;
      const light = Math.max(0.1, 0.65 + noise) ** 2 / (1 + 42 * band * band);
      const violet = (1 - u) * light, blue = u * light;
      sky.data[i] = 5 + 48 * violet + 10 * blue;
      sky.data[i + 1] = 7 + 22 * violet + 38 * blue;
      sky.data[i + 2] = 21 + 94 * violet + 86 * blue;
    }
  }
  dust.putImageData(sky, 0, 0);

  function resize() {
    const width = canvas.clientWidth, height = canvas.clientHeight;
    if (!width || !height) return;
    const dpr = Math.min(window.devicePixelRatio || 1, 2, 2560 / Math.max(width, height));
    canvas.width = Math.round(width * dpr);
    canvas.height = Math.round(height * dpr);
    ctx.scale(dpr, dpr);
    if (width < height) {
      ctx.save();
      ctx.transform(0, -1, -1, 0, width, height);
      ctx.drawImage(clouds, 0, 0, height, width);
      ctx.restore();
    } else {
      ctx.drawImage(clouds, 0, 0, width, height);
    }
    seed = 19;
    for (let i = 0; i < width * height / 450; i++) {
      const x = random() * width, y = random() * height;
      const brightness = random() ** 5;
      const size = 0.55 + brightness * 1.1;
      ctx.fillStyle = i % 3 ? "#bcd0ff" : "#e7d5ff";
      ctx.globalAlpha = 0.22 + 0.6 * brightness;
      ctx.fillRect(x, y, size, size);
      if (brightness < 0.93) continue;
      const glow = ctx.createRadialGradient(x, y, 0, x, y, 6);
      glow.addColorStop(0, "#acbbff88");
      glow.addColorStop(0.4, "#acbbff1e");
      glow.addColorStop(1, "#829fff00");
      ctx.fillStyle = glow;
      ctx.fillRect(x - 8, y - 8, 16, 16);
      if (brightness > 0.975) {
        ctx.fillRect(x - 6, y, 12, 1);
        ctx.fillRect(x, y - 7, 1, 14);
      }
    }
    ctx.globalAlpha = 1;
  }
  new ResizeObserver(resize).observe(canvas);
}
