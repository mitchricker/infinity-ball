# Infinity Ball

An infinitely moddable yes/no/maybe ball you can shake to
make an illusionary die rise through the goo.

Infinity Ball is a data-driven parody fortune device. Instead of a
physical die with a fixed set of answers, it uses a growing collection
of community-created response packs.

Ask a question. Shake the ball. Receive questionable wisdom.

## Features

- Simple Python implementation
- Data-driven JSON response packs
- Unlimited community extensions
- Supports any language, theme, or style
- Keeps answer probabilities consistent
- No database required

## How It Works

The default distribution is:

    YES       50%
    UNCLEAR   25%
    NO        25%

The program first chooses an answer category, then randomly selects
a response from all installed responses in that category.

Adding more responses does not change the odds.

## Installation

Requirements:

    Python 3.9+

Clone or download the project:

    git clone https://github.com/mitchricker/infinity-ball.git

Run:

    python main.py

## Adding Mods

Create a JSON file in the "mods" directory.

Example:

    {
      "name": "Pirate Pack",
      "id": "pirate",
      "version": 1,
      "author": "Someone",
      "responses": [
        {
          "category": "yes",
          "text": "Aye, the winds favor ye."
        },
        {
          "category": "unclear",
          "text": "The fog hides the answer."
        },
        {
          "category": "no",
          "text": "Nay, that ship has sailed."
        }
      ]
    }

Valid categories:

    yes
    unclear
    no

Mods can contain as many or as few responses as desired.

## Ideas For Mods

- Other languages
- Emoji-only answers
- Fantasy wizard mode
- Corporate jargon
- Programmer jokes
- Historical personalities
- Regional slang
- Completely random nonsense

## Contributing

Add your own response packs, improve the code, or suggest new features.

The goal is to create the largest collection of questionable advice
ever assembled.

## License

MIT License

Copyright (c) 2026 Infinity Ball contributors

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the
following conditions:

The above copyright notice and this permission notice shall be included
in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL
THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR
OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER
DEALINGS IN THE SOFTWARE.
