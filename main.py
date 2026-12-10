from pathlib import Path

# The single forecast line below is the whole entry; main() only writes it out.
ENTRY = (
    "BTC closes tomorrow at $51,400 as the $632M of spot-ETF buying "
    "from Dec 7-8 forces shorts who faded $50,000 to cover."
)


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
