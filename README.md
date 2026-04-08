# ZFS Destroy Interactive

A command-line utility to interactively destroy ZFS snapshots in a dataset.

## Description

This Python script allows you to safely destroy ZFS snapshots one by one with interactive confirmation. It lists all snapshots in the specified dataset, shows their sizes, and prompts for confirmation before destroying each one.

## Requirements

- Python 3
- ZFS utilities installed and accessible (typically requires root or appropriate permissions)
- A ZFS dataset with snapshots

## Installation

1. Clone or download the repository.
2. Ensure the script is executable: `chmod +x zfs_destroy_interactive.py`
3. (Optional) Move to a directory in your PATH for global access.

## Usage

```bash
python3 zfs_destroy_interactive.py <dataset>
```

Replace `<dataset>` with the name of your ZFS dataset (e.g., `tank/data`).

The script will:
1. Verify the dataset exists.
2. List all snapshots with their sizes.
3. Prompt for each snapshot: "Destroy snapshot '<name>' (size: <size>)? [y/n]:"
4. Destroy the snapshot if you enter 'y', skip if 'n'.
5. Display a summary at the end.

## Example

```bash
$ python3 zfs_destroy_interactive.py tank/backup
Found 3 snapshot(s) in 'tank/backup':
  tank/backup@2023-01-01 (1.2G)
  tank/backup@2023-01-02 (1.5G)
  tank/backup@2023-01-03 (800M)

Destroy snapshot 'tank/backup@2023-01-01' (size: 1.2G)? [y/n]: y
Destroyed: tank/backup@2023-01-01

Destroy snapshot 'tank/backup@2023-01-02' (size: 1.5G)? [y/n]: n
Skipped: tank/backup@2023-01-02

Destroy snapshot 'tank/backup@2023-01-03' (size: 800M)? [y/n]: y
Destroyed: tank/backup@2023-01-03

Summary: 2 destroyed, 1 skipped.
```

## Safety Notes

- This tool permanently destroys snapshots. Ensure you have backups if needed.
- Requires appropriate ZFS permissions.
- Use Ctrl+C to cancel at any prompt.

## License

This project is released under the MIT License.