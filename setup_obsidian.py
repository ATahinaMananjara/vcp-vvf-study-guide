"""Install the course theme and plugins from their upstream releases."""
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen


def install():
    root = Path(__file__).resolve().parent
    config = root / ".obsidian"
    packages = json.loads((root / "obsidian-packages.json").read_text(encoding="utf8"))
    enabled = config / "community-plugins.json"
    plugins = json.loads(enabled.read_text(encoding="utf8")) if enabled.exists() else []
    with TemporaryDirectory(dir=config) as temp:
        pending = []
        for folder, package in packages.items():
            target = (config / folder).resolve()
            if target.parent not in (config / "themes", config / "plugins"):
                raise ValueError(folder)
            if target.exists():
                print("Keeping existing folder:", folder)
                continue
            stage = Path(temp) / target.name
            stage.mkdir()
            print("Downloading", folder, flush=True)
            for name, expected in package["files"].items():
                if name not in {"manifest.json", "theme.css", "styles.css", "main.js"}:
                    raise ValueError(name)
                url = package["source"] + "/" + name
                if not url.startswith(("https://github.com/", "https://raw.githubusercontent.com/")):
                    raise ValueError(url)
                with urlopen(url, timeout=60) as response:
                    content = response.read()
                if sha256(content).hexdigest() != expected:
                    raise ValueError("Unexpected file contents at " + url)
                (stage / name).write_bytes(content)
            pending.append((stage, target))
        for stage, target in pending:
            target.parent.mkdir(exist_ok=True)
            stage.rename(target)
            if target.parent.name == "plugins" and target.name not in plugins:
                plugins.append(target.name)
        enabled.write_text(json.dumps(plugins, indent=2) + "\n", encoding="utf8")
    print("Open the course in Obsidian. Review the community plugin prompt if shown.")


if __name__ == "__main__":
    install()
