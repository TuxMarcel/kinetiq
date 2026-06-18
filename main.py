#!/usr/bin/env python3
"""Kinetiq – 2D Physics Simulation Framework"""
import argparse
import importlib
import random
from pathlib import Path
from typing import Any, Dict, List

from core.registry import worlds, engines, entities
from pipeline.runner import SimulationRunner


def discover_worlds():
    """Importiert alle worlds/*/scene.py Dateien automatisch"""
    worlds_dir = Path(__file__).parent / "worlds"
    for scene_file in sorted(worlds_dir.glob("*/scene.py")):
        world_name = scene_file.parent.name
        importlib.import_module(f"worlds.{world_name}.scene")


def interactive_menu() -> Dict[str, Any]:
    """Interaktives Menü"""
    available_worlds = sorted(worlds.list_all().items())
    
    print("\n=== Kinetiq – Physics Simulation ===\n")
    print("Available Worlds:")
    for i, (name, cls) in enumerate(available_worlds, 1):
        desc = getattr(cls, "description", "")
        print(f"  {i:2d}. {name:30s} {desc}")
    print()

    # World auswählen
    while True:
        raw = input("World (enter number): ").strip()
        if raw.isdigit():
            idx = int(raw) - 1
            if 0 <= idx < len(available_worlds):
                choice = available_worlds[idx][0]
                break
        print(f"Enter a number 1-{len(available_worlds)}")

    # FPS
    while True:
        raw = input("FPS (60): ").strip()
        fps = int(raw) if raw else 60
        if 1 <= fps <= 120:
            break
        print("FPS must be between 1 and 120")

    # Duration
    dur_str = input("Duration in seconds (10): ").strip()
    duration = float(dur_str) if dur_str else 10.0

    # Seed
    seed_str = input("Seed (nothing = random): ").strip()
    seed = int(seed_str) if seed_str else 0

    # Quality
    print("\nQuality presets: low, balanced, high, ultra")
    quality = input("Quality (balanced): ").strip() or "balanced"

    return {
        "world": choice,
        "fps": fps,
        "duration": duration,
        "seed": seed,
        "quality": quality,
    }


def run_world(args: Dict[str, Any]) -> None:
    """World ausführen"""
    world_cls = worlds.get(args["world"])
    world = world_cls()
    
    # Seed setzen
    if args["seed"] == 0:
        world.seed = random.randint(1, 999999)
    else:
        world.seed = args["seed"]
    
    random.seed(world.seed)

    # Runner erstellen
    runner = SimulationRunner(
        world,
        args["fps"],
        args["duration"],
        world.seed,
        args["quality"],
    )

    # Output-Pfad
    output_path = args.get("output") or str(
        Path(__file__).parent / "output" / f"{args['world']}_{world.seed}.mp4"
    )
    (Path(__file__).parent / "output").mkdir(exist_ok=True)

    # Rendern
    runner.run(output_path)


def cli() -> None:
    """CLI Entry-Point"""
    discover_worlds()

    parser = argparse.ArgumentParser(
        description="Kinetiq – 2D Physics Simulation Framework"
    )
    parser.add_argument("world", nargs="?", help="World name")
    parser.add_argument("--list", "-l", action="store_true", help="List worlds")
    parser.add_argument("--fps", type=int, default=60, help="Frames per second")
    parser.add_argument("--duration", type=float, default=10.0, help="Duration in seconds")
    parser.add_argument("--seed", type=int, default=0, help="Random seed (0 = random)")
    parser.add_argument("--output", "-o", default=None, help="Output MP4 path")
    parser.add_argument(
        "--quality",
        choices=["low", "balanced", "high", "ultra"],
        default="balanced",
        help="Quality preset",
    )

    args = parser.parse_args()

    if args.list:
        print("Available worlds:")
        for name, cls in sorted(worlds.list_all().items()):
            desc = getattr(cls, "description", "")
            print(f"  {name:30s} {desc}")
        return

    if args.world:
        run_world({
            "world": args.world,
            "fps": args.fps,
            "duration": args.duration,
            "seed": args.seed,
            "output": args.output,
            "quality": args.quality,
        })
    else:
        params = interactive_menu()
        run_world(params)


if __name__ == "__main__":
    cli()