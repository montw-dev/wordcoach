from rich import print
from collections.abc import Callable
from pathlib import Path


import sys
import os



loaded_samples = list()


def safeCancel(f: Callable):
    def newf(*args, **kwargs):
        try:
            f(*args, **kwargs)

        except KeyboardInterrupt:
            print("\n\n[yellow bold]Quitting program[/yellow bold]")
            sys.exit()

    return newf




def loadToSample(src: Path):
    """
    Import a sample of terms from a file

    :param str src: The path to the file
    :return: A dict of the parsed sample
    :rtype: dict
    """

    sec = str()
    row = list()

    with open(src) as file:
        raw_sample = file.read()

        new_term_sep = raw_sample[0]
        term_def_sep = raw_sample[1]

        sample = {
        "_?sampleName": os.path.basename(file.name)
        }

        print(f"[blue][bold]::[/bold] Loading sample [i]{sample["_?sampleName"]}[/i]... [/blue]", end="")

        for i in raw_sample[2:]:
            if i == new_term_sep:
                row.append(sec)
                sec = str()

                sample.update([row]) # type: ignore
                row = list()

            elif i == term_def_sep:
                row.append(sec)
                sec = str()

            else:
                sec += i

    print("[blue bold]done[/blue bold]")

    loaded_samples.append(sample)

    return sample



def startPractice(sample: dict, repractice: bool=False):
    """
    Start a practice session from a sample

    :param str sample: The sample dict to be used
    :param bool repractice: Wether to repeat practice later (WIP)
    """


    clean_sample = dict()

    errors = list()

    for i in sample:
        if not i[:2] == "_?":
            clean_sample.update([[i, sample[i]]]) # type: ignore

    if repractice:
        print(f"[blue]:: Repractice of [i]{sample["_?sampleName"]}[/blue]")

    else:
        print(f"[bold blue]:: Starting practice from sample [i]{sample["_?sampleName"]}[/bold blue][/i][blue]")

    for term in clean_sample:
        termIndex = list(clean_sample).index(term) + 1

        print(f"\n | [blue]({termIndex}/{len(clean_sample)}) {term}[/blue]")
        answer = input(" : ")

        if answer == clean_sample[term]:
            print(" [bold green]\u2713 Correct")

        else:
            while answer != clean_sample[term]:
                print(f" [bold red]\u03C7 {clean_sample[term]}", end="")
                answer = input(" ~ ")



def loadArgs():
    """
    Load the arguments input in the script as paths
    """

    global HOMEDIR
    
    try:
        HOMEDIR = Path(sys.argv[1])

    except IndexError:
        print("[yellow]You must provide the path to the directory where the samples are stored[/yellow]")
        sys.exit()

    for file in HOMEDIR.iterdir():
        loadToSample(file)



def mainMenu():
    print("[bold blue]\nChoose a sample to practice.[/bold blue] [blue]Enter its respective number:[/blue]\n")
    
    for sample in loaded_samples:
        name = sample["_?sampleName"]

        print(f"- [bold][blue]({loaded_samples.index(sample) + 1})[/bold][i] {name}[/i][/blue]")

    a = int(input("\n: "))

    startPractice(loaded_samples[a-1])



if __name__ == "__main__":
    loadArgs()
    mainMenu()