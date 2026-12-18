import argparse
from pathlib import Path

from nicegui import ui

from .items import load_bank
from .practice import Event, advance, learner_view, start
from .ui import render_attempt
from .validate import validate_bank


def main() -> None:
    parser = argparse.ArgumentParser(description="Practise one exercise locally.")
    parser.add_argument("--no-browser", action="store_true")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()
    bank = load_bank(Path(__file__).resolve().parents[1] / "content")
    if errors := validate_bank(bank):
        parser.error("\n".join(errors))
    item = bank["filter-fit.case"]

    @ui.page("/")
    @ui.page("/practice")
    def practice():
        attempt = start(item)

        @ui.refreshable
        def display():
            current = attempt

            def dispatch(event: Event):
                nonlocal attempt
                if current is attempt:
                    attempt = advance(item, current, event)
                    display.refresh()

            render_attempt(learner_view(item, current), dispatch)

        ui.colors(primary="#136348")
        ui.add_css(Path(__file__).with_name("practice.css"))
        display()

    ui.run(host="127.0.0.1", port=args.port, title="Math Trainer",
           show=False if args.no_browser else "/practice", reload=False,
           language="en-US", tailwind=False)


if __name__ == "__main__":
    main()
