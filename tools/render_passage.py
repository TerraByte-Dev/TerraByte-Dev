"""Export three views of Passage from its WebGL renderer and point data."""
import argparse
import base64
import io
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ASSETS = Path(__file__).resolve().parents[1] / "assets"
FPS = 15
SECONDS = 4

# The center camera turns around the scan. Keys' two bars repeat every four
# seconds. The orbit rocks with the camera so the last frame joins the first.
STAGE = """
async ([moduleURL, encoded]) => {
  const {createCloud} = await import(moduleURL);
  const raw = Uint8Array.from(atob(encoded), c => c.charCodeAt(0));
  const canvas = document.createElement("canvas");
  canvas.width = 640;
  canvas.height = 486;
  const gl = canvas.getContext("webgl2", {
    alpha:false, antialias:false, depth:false, preserveDrawingBuffer:true
  });
  if (!gl) throw new Error("WebGL 2 unavailable");
  const render = createCloud(gl, raw, true);
  const strip = document.createElement("canvas");
  strip.width = 1200;
  strip.height = 304;
  const ctx = strip.getContext("2d", {alpha:false});
  ctx.imageSmoothingQuality = "high";
  window.frame = t => {
    const phase = t * Math.PI / 2;
    const swing = Math.sin(phase);
    const keys = t + .55;
    const shots = [
      [0, .68*swing, .05+.23*swing, .08+.13*Math.sin(phase*2), 1.03],
      [2, 0, .27+.73*swing, .08+.14*(1-Math.cos(phase)), 1.04],
      [3, keys, -.05+.09*(Math.sin(.55*.74)-Math.sin(keys*.74)), .08+.05*swing, 1.08],
    ];
    shots.forEach(([id, sec, yaw, pitch, zoom], i) => {
      render({clock:4*id, seconds:[sec,0], aim:[yaw,pitch], zoom, ratio:1});
      ctx.drawImage(canvas, 400*i, 0, 400, 304);
    });
    return strip.toDataURL().split(",")[1];
  };
}
"""


def encoded(path):
    return base64.b64encode(path.read_bytes()).decode("ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="directory with cloud.js and forms.bin")
    parser.add_argument("--channel", help="Playwright browser channel, e.g. chrome")
    args = parser.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=args.channel, args=["--enable-unsafe-swiftshader"])
        page = browser.new_page()
        page.evaluate(STAGE, ["data:text/javascript;base64," + encoded(args.source / "cloud.js"),
                              encoded(args.source / "forms.bin")])
        frames = []
        for i in range(FPS * SECONDS):
            data = base64.b64decode(page.evaluate("t => frame(t)", i / FPS))
            frames.append(Image.open(io.BytesIO(data)).convert("RGB"))
        browser.close()

    times = [round(i * 1000 / FPS) for i in range(len(frames) + 1)]
    frames[0].save(ASSETS / "passage-still.webp", quality=95, method=6)
    frames[0].save(ASSETS / "passage.webp", save_all=True, append_images=frames[1:],
                   duration=[b - a for a, b in zip(times, times[1:])],
                   loop=0, quality=80, method=5)


if __name__ == "__main__":
    main()
