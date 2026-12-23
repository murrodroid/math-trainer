"""Small deterministic signal experiments. No network or numerical library needed."""

from cmath import exp
from math import cos, floor, pi, sin, sqrt

from nicegui import ui


def plot(lines, low, high, left, right, *, points=(), bars=False):
    """Equally spaced traces over one horizontal interval, on a shared vertical scale."""
    def xy(i, values):
        return 40 + 460 * i / (len(values)-1), 16 + 138 * (high-values[i]) / (high-low)

    svg = []
    for value in (high, low, *([0] if low < 0 < high else [])):
        y = 16 + 138 * (high-value) / (high-low)
        svg.append(f'<path d="M40 {y}h460" stroke="var(--grid)"/>'
                   f'<text x="32" y="{y+5}" text-anchor="end">{value:g}</text>')
    for values, colour in zip(lines, ("pine", "plot-gold")):
        coords = [xy(i, values) for i in range(len(values))]
        if bars:
            for x, y in coords:
                svg.append(f'<path d="M{x:.1f} 154V{y:.2f}" stroke="var(--pine)" stroke-width="9"/>')
        else:
            path = " ".join(f"{x:.2f},{y:.2f}" for x, y in coords)
            dash = 'stroke-dasharray="6 4"' if colour == "plot-gold" else ""
            svg.append(f'<polyline points="{path}" fill="none" stroke="var(--{colour})" stroke-width="2.6" {dash}/>')
    for i in range(len(points)):
        x, y = xy(i, points)
        svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="var(--plot-gold)"/>')
    svg.append(f'<text x="40" y="178">{left}</text><text x="500" y="178" text-anchor="end">{right}</text>')
    return "".join(svg)


def quantise(bits):
    step = 2 / (2 ** bits)
    wave = [0.94 * sin(i*pi/40) if i % 40 else 0.0 for i in range(161)]
    rounded = [step * (floor(v/step)+0.5) for v in wave[::8]]
    return (plot([wave], -1, 1, "0 ms", "20 ms", points=rounded),
            f"At {bits} bits the dots use {2**bits} possible levels over ±1 V. "
            f"The step is {step:g} V and the largest possible in-range error is {step/2:g} V.")


def aliases(hz):
    folded = abs((hz + 6) % 12 - 6)
    def wave(f):
        return [cos(2*pi*f*n/360) for n in range(361)]
    x = wave(hz)
    return (plot([x, wave(folded)], -1, 1, "0 s", "1 s", points=x[::30]),
            f"The {hz} Hz cosine and the dashed {folded} Hz cosine give the same dots at 12 samples per second. "
            "Above 6 Hz the two curves separate between samples.")


def spectrum(bin_offset):
    cycles = 5 + bin_offset
    samples = [exp(2j*pi*cycles*n/32) for n in range(32)]
    levels = [abs(sum(v*exp(-2j*pi*k*n/32) for n, v in enumerate(samples)))/32 for k in range(32)]
    return (plot([levels], 0, 1, "Bin 0", "Bin 31", bars=True),
            f"A unit complex tone completes {cycles:g} cycles in 32 samples. "
            f"Peak DFT magnitude divided by 32 is {max(levels):.3f}. "
            f"Bin 5 holds {100*levels[5]**2:.1f}% of the energy.")


def smoother(a):
    gain = [(1-a)/abs(1-a*exp(-1j*pi*i/120)) for i in range(121)]
    return (plot([gain], 0, 1, "DC", "Nyquist"),
            f"With previous-output weight {a:g} and input weight {1-a:g}, steady sinusoidal gain "
            f"is one at DC and {gain[-1]:.3f} at Nyquist.")


def spectrogram(length):
    # A two-note recording at 128 Hz. All windows use the same zero-padded 64-point frequency grid.
    x = [cos(2*pi*n*(16 if n < 128 else 40)/128) for n in range(256)]
    frames = list(range(0, 257-length, 4))
    width = 460/len(frames)
    weights = [0.5-0.5*cos(2*pi*n/length) for n in range(length)]
    svg = []
    for k in range(33):
        kernel = [w * exp(-2j*pi*n*k/64) for n, w in enumerate(weights)]
        for col, start in enumerate(frames):
            mag = abs(sum(x[start+n]*z for n, z in enumerate(kernel)))/sum(weights)
            svg.append(f'<rect x="{40+width*col:.2f}" y="{148-4*k}" width="{width+.1:.2f}" '
                       f'height="4.1" fill="var(--pine)" opacity="{min(1,(2*mag)**2):.4f}"/>')
    svg.append(f'<text x="2" y="20">64</text><text x="14" y="150">0</text>'
               f'<text x="40" y="177">0 s</text><text x="500" y="177" text-anchor="end">{frames[-1]/128:g} s</text>')
    return ("".join(svg), f"Time runs by frame start. Frequency rises in Hz. Stronger "
            f"colour means more power. Each Hann window covers {length/128:g} s. "
            "The tone jumps from 16 to 40 Hz at 1 s. The hop stays at four samples.")


def tracking(mu):
    def errors(q):
        history = [0.]
        for _ in range(24):
            history.append((1-mu)**2*history[-1]+mu**2+q)
        return history
    fixed, drifting = errors(0), errors(1)
    return (plot([fixed, drifting], 0, 6, "Start", "24 updates"),
            f"Mean squared gap after 24 updates is {fixed[-1]:.3f} for the fixed level and "
            f"{drifting[-1]:.3f} for the dashed random walk with unit drift variance. Both start exactly on target.")


def shrinkage(tau):
    z = [i/20 for i in range(-60, 61)]
    out = [max(v-tau, 0) + min(v+tau, 0) for v in z]
    return (plot([out, z], -3, 3, "Input −3", "Input +3"),
            f"Magnitudes up to {tau:g} map to zero. Larger magnitudes shrink by {tau:g}. "
            "The dashed diagonal leaves coefficients unchanged.")


def kalman(variance):
    gain = 1/(1+variance)
    def density(mean, var):
        return [exp(-0.5*(i/25-mean)**2/var).real / sqrt(2*pi*var) for i in range(-75, 126)]
    return (plot([density(3*gain, 1-gain), density(0, 1)], 0, 1, "State −3", "State +5"),
            f"A direct reading of 3 moves the mean from 0 to {3*gain:.2f} with gain {gain:.2f}. "
            f"The dashed prior has unit variance. The updated density has variance {1-gain:.2f}.")


def kernel(width):
    y = [exp(-0.5*(i/25/width)**2).real for i in range(-100, 101)]
    return (plot([y], 0, 1, "Input −4", "Input +4"),
            f"Gaussian kernel similarity to the centre is {y[125]:.3f} one unit away "
            f"and {y[150]:.3f} two units away. Larger bandwidths connect more distant inputs.")


LABS = {
    "sampling": ("What happens to the rounding error if you add one bit?", "Bit depth", 1, 6, 1, 3, quantise),
    "reconstruction": ("At 12 samples per second, which other zero-phase cosines from 1 to 18 Hz give the same samples as a 4 Hz cosine?", "Tone in Hz", 1, 18, 1, 8, aliases),
    "dft": ("Where does energy go between adjacent bins?", "Offset from bin 5", 0, 1, .05, .35, spectrum),
    "filters": ("What happens to fast fluctuations as memory increases?", "Feedback weight", 0, .95, .05, .75, smoother),
    "stft": ("How does a longer window affect the two ridges and their transition?", "Window samples", 16, 64, 8, 32, spectrogram),
    "lms": ("Will the same step work best for a fixed level and a drifting one?", "Step size", .1, 1, .05, .25, tracking),
    "shrinkage": ("Which coefficients survive a higher threshold?", "Threshold", 0, 2.5, .1, 1, shrinkage),
    "kalman": ("How much should a noisy observation move the estimate?", "Sensor variance", .25, 6, .25, 1, kalman),
    "kernels": ("Which inputs count as close to zero?", "Bandwidth", .25, 3, .25, 1, kernel),
}


def render(key, viewed):
    question, label, low, high, step, start, draw = LABS[key]
    ui.html("Experiment", tag="h2").props("id=experiment tabindex=-1")
    ui.label(question)

    @ui.refreshable
    def experiment(opened=False):
        if not opened:
            with ui.row().classes("actions"):
                ui.button("I have a prediction", on_click=lambda: experiment.refresh(True)).props("unelevated no-caps")
                ui.button("Skip prediction", on_click=lambda: experiment.refresh(True)).props("flat no-caps")
            return
        viewed()
        with ui.element("div").classes("signal-plot"):
            chart = ui.html().props('aria-hidden=true')
            caption = ui.label().classes("note")
            slider = ui.slider(min=low, max=high, step=step, value=start).props(f'aria-label="{label}"')
            report = ui.label().props("role=status")

            def update():
                value = slider.value
                svg, reading = draw(value)
                chart.set_content(f'<svg viewBox="0 0 526 190" fill="var(--prose)">{svg}</svg>')
                caption.set_text(f"{label} · {value:g}")
                report.set_text(reading)

            slider.on_value_change(update)
            update()
        ui.label("Explain what changed using the rule above.").classes("note")
        ui.button("Predict again", on_click=lambda: experiment.refresh(False)).props("flat no-caps")

    experiment()
