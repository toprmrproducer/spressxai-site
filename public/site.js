// ## read 2026-12-05 codex: Renders the temporary waveform and progressively enhances art and example selection.
// ## section: Waveform artwork
const canvas = document.querySelector(".hero-art canvas");
const drawing = canvas?.getContext("2d");
if (drawing) {
  const paint = (color, x, y, width, height) => {
    drawing.fillStyle = color;
    drawing.fillRect(x, y, width, height);
  };
  paint("#c3d6ff", 0, 0, 256, 192);
  paint("#d8e5ff", 0, 0, 256, 42);
  paint("#b6ccfb", 0, 145, 256, 47);
  for (let x = 4; x < 256; x += 6) {
    for (let y = 5; y < 192; y += 6) {
      paint("#9eb6ee", x, y, 1, 1);
    }
  }

  // An abstract sound envelope divided into three tonal bands.
  const heights = [
    5, 9, 13, 20, 28, 39, 53, 60, 48, 35, 23, 14, 20, 32, 49, 68, 75, 67, 52,
    34, 22, 28, 39, 47, 38, 24, 13, 9, 5,
  ];
  paint("#5877cc", 11, 95, 234, 1);
  heights.forEach((height, index) => {
    const x = 14 + index * 8;
    const top = 96 - height;
    paint("#153b94", x, top, 6, height * 2);
    paint("#2859c8", x, top, 6, Math.ceil(height * 0.62));
    paint(
      "#456de0",
      x + 5,
      top + 4,
      1,
      height * 2 - 8 > 0 ? height * 2 - 8 : 1,
    );
    if (height > 24) paint("#e8f788", x + 1, top - 5, 3, 3);
  });

  const markers = [
    [19, 27],
    [224, 36],
    [40, 156],
    [221, 153],
  ];
  for (const [x, y] of markers) {
    paint("#edf5ff", x, y + 3, 7, 1);
    paint("#edf5ff", x + 3, y, 1, 7);
  }
  paint("#e8f788", 12, 174, 9, 7);
  paint("#668be1", 23, 174, 9, 7);
  paint("#183d97", 34, 174, 9, 7);
  for (let x = 177; x < 244; x += 7) paint("#6884cb", x, 178, 4, 1);
}

// ## section: Optional illustration assets
for (const slot of document.querySelectorAll(".art-slot")) {
  const artwork = globalThis.spressArt?.[slot.dataset.slot];
  const name = typeof artwork === "string" ? artwork : artwork?.file;
  if (
    typeof name !== "string" ||
    !/^[a-z0-9][a-z0-9_-]*\.(avif|webp|png|jpe?g)$/i.test(name)
  )
    continue;

  const image = new Image();
  image.alt = typeof artwork?.alt === "string" ? artwork.alt : slot.dataset.alt;
  image.className = "asset-image";
  image.decoding = "async";
  image.loading = slot.dataset.slot === "hero" ? "eager" : "lazy";
  image.addEventListener("load", () => slot.replaceChildren(image), {
    once: true,
  });
  image.addEventListener("error", () => image.remove(), { once: true });
  slot.append(image);
  image.src = "./art/" + name;
}

// ## section: Example conversation selector
const examples = {
  clinic: [
    "Booking a clinic appointment",
    "Can I book a check-up for Saturday morning?",
    "I can check Saturday’s availability. Is this your first visit?",
    "Next step: check the clinic’s calendar, reserve an approved slot and pass the booking details to reception.",
  ],
  coaching: [
    "Finding the right coaching batch",
    "Is there a weekday evening batch for Class 11 maths?",
    "I can check the upcoming batches. Which days work for you?",
    "Next step: capture the student’s needs and send the admissions team the details for a callback.",
  ],
  realestate: [
    "Arranging a site visit",
    "Is the two-bedroom near the station available to see this weekend?",
    "I can pass that request to the property team. What time suits you?",
    "Next step: collect the preferred viewing time and send the enquiry to the agent for confirmation.",
  ],
};

const options = document.querySelector(".example-options");
const sampleFields = ["title", "caller", "agent", "outcome"].map((field) =>
  document.getElementById("sample-" + field),
);

options.addEventListener("change", (event) => {
  const conversation = examples[event.target.value];
  if (!conversation) return;
  sampleFields.forEach((field, index) => {
    field.textContent = conversation[index];
  });
});
options.hidden = false;
