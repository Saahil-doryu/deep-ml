def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    return sum(t*m for t, m in zip(taste, movie))
    pass
