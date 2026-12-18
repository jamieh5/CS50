import os
import random
import re
import sys

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages


def transition_model(corpus, page, damping_factor):
    dict_probality = {}

    # Adding every file into the new dict and given them a probality of 0
    for file in corpus:
        dict_probality[file] = 0
 
    # Calcultating the random probality and adding it to every key inside dict_probality
    random_probabilty = (1 - damping_factor) / len(corpus)
    for key in dict_probality:
        dict_probality[key] += random_probabilty
    # Handling the edge case if pages doesnt link to anything
    if len(corpus[page]) == 0:
        empty_probablity = damping_factor / len(corpus)
        for key in dict_probality:
            dict_probality[key] += empty_probablity
    else:
        # Calculation the probality and adding it to the keys
        probality = damping_factor / len(corpus[page])
        for key in dict_probality:
            if key in corpus[page]:
                dict_probality[key] += probality
    
    return dict_probality

def sample_pagerank(corpus, damping_factor, n):

    # Creating a new dict with every page in corpus and setting the initial value to 0
    rank_dict = {}
    for key in corpus:
        rank_dict[key] = 0

    # Randomizing the starting page
    first_page = random.choice(list(rank_dict))
    rank_dict[first_page] += 1
    current_page = first_page

    # Calculating the visits of a random pages
    for _ in range(n - 1):
        current_corpus = transition_model(corpus, current_page, damping_factor)
        random_page = random.choices(list(current_corpus.keys()), weights=list(current_corpus.values()))[0]
        rank_dict[random_page] += 1
        current_page = random_page

    for key in rank_dict:
        rank_dict[key] /= n

    return rank_dict

def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    raise NotImplementedError


if __name__ == "__main__":
    main()
