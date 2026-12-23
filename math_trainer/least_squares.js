// Keep the geometry and caption on the same input frame, even during key repeat.
customElements.define("fit-illustration", class extends HTMLElement {
  connectedCallback() {
    if (this.firstChild) return;
    this.innerHTML = `
      <figure class="fit-figure">
        <svg viewBox="0 0 328 277" fill="currentColor" role="img" aria-label="Projecting a measured pair onto the diagonal">
          <title class="plot-title">Projecting a measured pair onto the diagonal</title>
          <desc class="plot-desc">A fixed observation at (2,4) and a fitted point (t,t) are joined by the residual. Change t with the slider to vary the fit.</desc>
          <g class="grid" stroke="var(--muted)" opacity=".18"></g>
          <path d="M38 20V250H268" stroke="var(--muted)" fill="none"/>
          <g font-size="13"><text x="22" y="266">0</text><text x="123" y="269">2</text><text x="211" y="269">4</text><text x="17" y="167">2</text><text x="17" y="79">4</text></g>
          <path d="M38 250 258 30" stroke="var(--pine)" stroke-width="2.3" fill="none"/>
          <text x="266" y="29" fill="var(--pine)" font-size="14">model</text>
          <line class="residual" x1="126" y1="74" x2="104" y2="184" stroke="var(--plot-gold)" stroke-width="3"/>
          <path class="square" d="M160 108 l10 -10 10 10" fill="none" stroke="var(--pine)" stroke-width="2" visibility="hidden"/>
          <circle cx="126" cy="74" r="5.6" fill="var(--plot-gold)"/>
          <text x="126" y="58" fill="var(--warning)" text-anchor="middle" font-weight="600">(2, 4)</text>
          <circle class="point" cx="104" cy="184" r="6" fill="var(--pine)" stroke="var(--surface)" stroke-width="2"/>
          <text class="ptLabel" x="117" y="202" fill="var(--pine)">(1.5, 1.5)</text>
        </svg>
        <div class="fit-values">
          <label for="fit-value"></label>
          <output for="fit-value"></output>
        </div>
        <input id="fit-value" aria-label="Prediction t" type="range" min="0" max="5" step="0.1" value="1.5">
        <figcaption class="note"></figcaption>
      </figure>`;
    const get = selector => this.querySelector(selector);
    const slider = get("input");
    for (let i = 1; i <= 5; i++) {
      const line = document.createElementNS("http://www.w3.org/2000/svg", "path");
      line.setAttribute("d", "M38 " + (250 - 44*i) + "h220 M" + (38 + 44*i) + " 250v-220");
      get(".grid").append(line);
    }
    const update = () => {
      const t = slider.valueAsNumber, x = 38 + 44*t, y = 250 - 44*t;
      get(".point").setAttribute("cx", x);
      get(".point").setAttribute("cy", y);
      get(".residual").setAttribute("x2", x);
      get(".residual").setAttribute("y2", y);
      get(".ptLabel").setAttribute("x", x + (t < 0.6 ? 26 : 11));
      get(".ptLabel").setAttribute("y", Math.min(244, y + 22));
      get(".ptLabel").textContent = "(" + t + ", " + t + ")";
      get(".square").setAttribute("visibility", t === 3 ? "visible" : "hidden");
      get("label").textContent = "Prediction t = " + t;
      get("output").textContent = "Squared error " + Number(((t-2)**2 + (t-4)**2).toFixed(2));
      get("figcaption").textContent = t === 3
        ? "Minimum error. The residual is perpendicular to the diagonal."
        : (t < 3 ? "Increasing" : "Decreasing") + " the prediction slightly shortens the residual.";
    };
    slider.addEventListener("input", update);
    update();
  }
});
