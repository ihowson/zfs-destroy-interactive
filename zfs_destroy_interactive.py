#!/usr/bin/env python3
"""
ZFS Destroy Interactive

A command-line utility to interactively destroy ZFS snapshots in a dataset.
"""

import argparse
import subprocess
import sys

def main():
    parser = argparse.ArgumentParser(
        description="Interactively destroy ZFS snapshots in a dataset."
    )
    parser.add_argument(
        "dataset",
        help="Name of the ZFS dataset (e.g., 'tank/data')"
    )
    args = parser.parse_args()
    dataset = args.dataset

    # Check if dataset exists
    try:
        subprocess.run(
            ["zfs", "list", dataset],
            check=True,
            capture_output=True,
            text=True
        )
    except subprocess.CalledProcessError:
        print(f"Error: Dataset '{dataset}' not found or inaccessible.", file=sys.stderr)
        sys.exit(1)

    # Get list of snapshots
    try:
        result = subprocess.run(
            ["zfs", "list", "-t", "snapshot", "-r", dataset],
            capture_output=True,
            text=True,
            check=True
        )
        # Parse output: skip header, extract snapshot names and used space
        lines = result.stdout.strip().split('\n')
        snapshot_info = [(line.split()[0], line.split()[1]) for line in lines[1:] if line.strip()]
    except subprocess.CalledProcessError as e:
        print(f"Error listing snapshots for '{dataset}': {e}", file=sys.stderr)
        sys.exit(1)

    if not snapshot_info:
        print(f"No snapshots found in dataset '{dataset}'.")
        return

    print(f"Found {len(snapshot_info)} snapshot(s) in '{dataset}':")
    for snap, size in snapshot_info:
        print(f"  {snap} ({size})")

    # Interactive destruction
    destroyed_count = 0
    skipped_count = 0
    for snap, size in snapshot_info:
        while True:
            try:
                response = input(f"\nDestroy snapshot '{snap}' (size: {size})? [y/n]: ").strip().lower()
            except KeyboardInterrupt:
                print("\nOperation cancelled by user.")
                sys.exit(0)

            if response == 'y':
                try:
                    subprocess.run(
                        ["zfs", "destroy", snap],
                        check=True,
                        capture_output=True
                    )
                    print(f"Destroyed: {snap}")
                    destroyed_count += 1
                except subprocess.CalledProcessError as e:
                    print(f"Error destroying '{snap}': {e}", file=sys.stderr)
                break
            elif response == 'n':
                print(f"Skipped: {snap}")
                skipped_count += 1
                break
            else:
                print("Please enter 'y' or 'n'.")

    print(f"\nSummary: {destroyed_count} destroyed, {skipped_count} skipped.")

if __name__ == "__main__":
    main()