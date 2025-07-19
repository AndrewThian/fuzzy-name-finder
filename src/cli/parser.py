import click
from typing import Optional


@click.command()
@click.option(
    '--sentence', '-s',
    required=True,
    help='Input sentence to search for names'
)
@click.option(
    '--names-file', '-f',
    required=True,
    type=click.Path(exists=True),
    help='Path to JSON file containing array of names'
)
@click.option(
    '--threshold', '-t',
    default=75,
    type=click.IntRange(0, 100),
    help='Similarity threshold (0-100, default: 75)'
)
@click.option(
    '--algorithm', '-a',
    type=click.Choice(['levenshtein', 'jaro_winkler', 'token_set_ratio'], case_sensitive=False),
    default='levenshtein',
    help='Similarity algorithm to use'
)
def cli(sentence: str, names_file: str, threshold: int, algorithm: str) -> None:
    """Fuzzy name finder - Find names in sentences with typos and variations."""
    from ..core.matcher import FuzzyMatcher
    from ..data.loader import load_names_from_json
    from ..output.formatter import format_results
    from ..utils.exceptions import FuzzyFinderError
    
    try:
        names = load_names_from_json(names_file)
        
        if not names:
            raise FuzzyFinderError("No names found in the provided file")
        
        if not sentence.strip():
            raise FuzzyFinderError("Empty sentence provided")
        
        matcher = FuzzyMatcher(algorithm=algorithm, threshold=threshold)
        
        results = matcher.find_matches(sentence, names)
        
        formatted_output = format_results(results, sentence)
        click.echo(formatted_output)
        
    except FuzzyFinderError as e:
        click.echo(f"Error: {e}", err=True)
        raise click.Abort()
    except Exception as e:
        click.echo(f"Unexpected error: {e}", err=True)
        raise click.Abort()


if __name__ == '__main__':
    cli()