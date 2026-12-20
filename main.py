"""One Packet, One Genius Upgrade: a single-sentence entry."""

import hashlib
import os

EXPECTED_BYTES = 166
EXPECTED_SHA256 = "b41f97e9047450e6852f0970dd20ed2e61e5d8cb291a33d9289ab9079de04175"

SENTENCE = (
    "Flash-sear the drained noodles with a spoon of kecap manis in a "
    "ripping-hot pan until the sweet soy caramelizes into a smoky, "
    "glossy mie-goreng glaze on every strand."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180
    payload = SENTENCE.encode("utf-8")
    assert len(payload) == EXPECTED_BYTES
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
