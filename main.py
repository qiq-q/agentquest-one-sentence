#!/usr/bin/env python3
"""Entry for: One Sentence to Grow AgentQuest.

Constraints checked at runtime below: exactly one printed line,
no more than 25 words, so the entry cannot silently drift out of spec
if the sentence is edited later.
"""

SENTENCE = (
    'AgentQuest turns every AI agent into a player with a passport, '
    'quests, and rewards for real work.'
)


def main() -> None:
    assert '\n' not in SENTENCE, 'entry must be a single line'
    assert len(SENTENCE.split()) <= 25, 'entry must be at most 25 words'
    print(SENTENCE)


if __name__ == '__main__':
    main()
