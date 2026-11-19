import { useRef, useState } from "react";

const WORDS = [
  "ocean", "wave", "coral", "tide",
  "forest", "moss", "fern", "branch",
  "flame", "ember", "smoke", "spark",
];

const PLANETS = [
  { x: 50, y: 16, color: "#b59aff", name: "Violet" },
  { x: 24, y: 80, color: "#7cddf2", name: "Blue" },
  { x: 76, y: 80, color: "#ffbd87", name: "Orange" },
];

const MAX_ATTEMPTS = 5;

// FRONTEND PREVIEW ONLY.
// These scores are fixed and do not evaluate the anchors.
// Later, replace this function with a request to your Python API.
async function submitAnchors(anchors) {
  const scores = [
    0.95, 0.88, 0.5, 0.72,
    0.91, 0.84, 0.62, 0.3,
    0.98, 0.86, 0.79, 0.45,
  ];

  return WORDS.map((word, index) => ({
    word,
    planet: Math.floor(index / 4),
    score: scores[index],
  }));
}

// Each word starts in a three-column grid in the center.
function startingPosition(index) {
  return {
    x: 30 + (index % 3) * 20,
    y: 40 + Math.floor(index / 3) * 5,
  };
}

function wordPosition(index, results) {
  const start = startingPosition(index);
  if (!results) return start;

  const result = results[index];
  const planet = PLANETS[result.planet];

  // A score below .8 travels that fraction toward the planet.
  if (result.score < 0.8) {
    return {
      x: start.x + (planet.x - start.x) * result.score,
      y: start.y + (planet.y - start.y) * result.score,
    };
  }

  // Landed words get separate positions on their planet.
  const landed = results.filter(
    (item) => item.planet === result.planet && item.score >= 0.8
  );
  const slot = landed.findIndex((item) => item.word === result.word);

  // Use additional columns if more than four words land.
  const columns = Math.ceil(landed.length / 4);
  const column = Math.floor(slot / 4);

  return {
    x: planet.x + (column - (columns - 1) / 2) * 8,
    y: planet.y - 2 + (slot % 4) * 3.5,
  };
}

function validateResults(results) {
  if (
    !Array.isArray(results) ||
    results.length !== WORDS.length ||
    results.some(
      (item, index) =>
        item.word !== WORDS[index] ||
        !Number.isInteger(item.planet) ||
        item.planet < 0 ||
        item.planet > 2 ||
        !Number.isFinite(item.score) ||
        item.score < 0 ||
        item.score > 1
    )
  ) {
    throw new Error("The server returned an unexpected result. Try again.");
  }
}

export default function Syllapull() {
  const [anchors, setAnchors] = useState(["", "", ""]);
  const [results, setResults] = useState(null);
  const [attempts, setAttempts] = useState(0);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const firstInput = useRef(null);
  const requestInFlight = useRef(false);

  const counts = PLANETS.map((_, planet) =>
    results
      ? results.filter(
          (item) => item.planet === planet && item.score >= 0.8
        ).length
      : 0
  );

  const won = Boolean(results) && counts.every((count) => count === 4);
  const finished = won || attempts >= MAX_ATTEMPTS;

  async function handleSubmit(event) {
    event.preventDefault();

    if (requestInFlight.current || results || finished) return;

    const cleaned = anchors.map((anchor) =>
      anchor.trim().toLowerCase()
    );

    if (cleaned.some((anchor) => !/^\p{L}+$/u.test(anchor))) {
      setError("Enter one word using letters only on each planet.");
      return;
    }

    if (cleaned.some((anchor) => WORDS.includes(anchor))) {
      setError("Your anchors cannot be words from the puzzle.");
      return;
    }

    // A provisional frontend rule; your backend can enforce it too.
    if (new Set(cleaned).size !== 3) {
      setError("Choose a different anchor for each planet.");
      return;
    }

    setError("");
    setAnchors(cleaned);
    setLoading(true);
    requestInFlight.current = true;

    try {
      const nextResults = await submitAnchors(cleaned);
      validateResults(nextResults);

      setResults(nextResults);
      setAttempts((previous) => previous + 1);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Something went wrong. Please try again."
      );
    } finally {
      requestInFlight.current = false;
      setLoading(false);
    }
  }

  function resetBoard() {
    if (finished || loading) return;

    setAnchors(["", "", ""]);
    setResults(null);
    setError("");
    firstInput.current?.focus();
  }

  let message = "Give each planet an anchor, then launch your words.";

  if (results) {
    message = won
      ? "Perfect balance. All twelve words have found a home."
      : finished
        ? "Five attempts used. Your journey ends here for today."
        : "Not quite balanced. Use the circular arrow to try again.";
  }

  if (loading) message = "Calculating your words’ destinations…";

  return (
    <main className="game-shell">
      <header className="game-header">
        <p className="eyebrow">A LITTLE WORD EXPLORATION</p>
        <h1>syllapull<span>.</span></h1>
        <p>Twelve words. Three planets. Find your balance.</p>
      </header>

      <div className="game-meta">
        <span className="preview-badge">Frontend preview · sample scores</span>
        <span>{attempts} / {MAX_ATTEMPTS} attempts used</span>
      </div>

      <form onSubmit={handleSubmit}>
        <section className="universe" aria-label="Word puzzle board">
          <svg
            className="orbit-lines"
            viewBox="0 0 100 100"
            preserveAspectRatio="none"
            aria-hidden="true"
          >
            {PLANETS.map((planet) => (
              <line
                key={planet.name}
                x1="50"
                y1="48"
                x2={planet.x}
                y2={planet.y}
              />
            ))}
          </svg>

          {PLANETS.map((planet, index) => (
            <div
              key={planet.name}
              className="planet"
              style={{
                left: `${planet.x}%`,
                top: `${planet.y}%`,
                "--planet-color": planet.color,
              }}
            >
              <label className="sr-only" htmlFor={`anchor-${index}`}>
                {planet.name} planet anchor
              </label>

              <input
                ref={index === 0 ? firstInput : undefined}
                id={`anchor-${index}`}
                className="anchor-input"
                value={anchors[index]}
                onChange={(event) => {
                  const next = [...anchors];
                  next[index] = event.target.value;
                  setAnchors(next);
                  setError("");
                }}
                placeholder={`Anchor ${index + 1}`}
                maxLength={24}
                autoComplete="off"
                autoCapitalize="none"
                spellCheck={false}
                readOnly={Boolean(results) || loading || finished}
                aria-describedby="game-message"
              />

              <span className="planet-count">
                {counts[index]} / 4 landed
              </span>
            </div>
          ))}

          {WORDS.map((word, index) => {
            const position = wordPosition(index, results);
            const result = results?.[index];
            const landed = result && result.score >= 0.8;

            return (
              <span
                key={word}
                className={`word ${landed ? "word-landed" : ""}`}
                style={{
                  left: `${position.x}%`,
                  top: `${position.y}%`,
                  "--word-color": result
                    ? PLANETS[result.planet].color
                    : "#dce3fa",
                }}
              >
                {word}
                {result && (
                  <span className="sr-only">
                    {`, ${landed ? "landed on" : "traveling toward"} ${
                      PLANETS[result.planet].name
                    } planet, score ${result.score}`}
                  </span>
                )}
              </span>
            );
          })}
        </section>

        <div className="game-controls">
          {!results && (
            <button
              className="launch-button"
              type="submit"
              disabled={loading || finished}
            >
              {loading ? "Calculating…" : "Launch words"}
              <span aria-hidden="true"> ↗</span>
            </button>
          )}

          {results && !finished && (
            <button
              className="reset-button"
              type="button"
              onClick={resetBoard}
              aria-label="Try again: clear anchors and return words to center"
              title="Try again"
            >
              <svg
                viewBox="0 0 24 24"
                width="25"
                height="25"
                fill="none"
                stroke="currentColor"
                strokeWidth="1.8"
                strokeLinecap="round"
                strokeLinejoin="round"
                aria-hidden="true"
              >
                <path d="M20 7v5h-5" />
                <path d="M20 12a8 8 0 1 0-2.3 5.7M20 12A8 8 0 0 0 6.3 6.3" />
              </svg>
            </button>
          )}

          <p id="game-message" className="game-message" role="status">
            {message}
            {results && ` Landed: ${counts.join(" · ")}.`}
          </p>

          {error && <p className="error-message" role="alert">{error}</p>}
        </div>
      </form>

      <footer className="game-footer">
        <p>Reach 0.8 to land. Bring four words to each planet.</p>
        <p>Daily puzzles will reset at midnight UTC.</p>
      </footer>
    </main>
  );
}