# wordcoach
_Name is currently a work in progress and mostly a placeholder_


**wordcoach** is command line based tool, written in Python, aimed at assisting in the
memorization of pairs of terms and definitions. It is currently pretty barebones, with
the following features:

- **Loading your own list of definitions** ("samples") to practice;
- **Snappy practice** of samples;

...and that's about it. Though I have a few more features in mind:

- **Support for sample folders** to keep your workspace tidy;
- **A better practice mode** with new features, such as looping through terms you got
wrong;
- **Different practice modes** such as word games;
- **Built-in sample editor** so you don't have to deal with the raw files yourself;
- **A proper config file** as an alternative to the status quo (no config at all).

## Sample loading
You may give the (relative) path to the directory of your samples as an argument:

`python -m src.wordcoach path/to/the/sample/dir`

A sample files should be nothing more than a text file, and is parsed the following
way:
- **The first character** in the file is the character separating each term-def pair;
- **The second character** in the file is the character separating the term from its 
definition in each pair;
- The rest of the file contains the respectively separated term-def pairs, with
no newlines.

_Example:_ Filename `my_sample`

`;§usa§english;france§french;uk§english`

...where `;` separates pairs, and `§` separates terms and definitions.