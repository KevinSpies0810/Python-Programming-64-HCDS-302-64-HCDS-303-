#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 13:31:20 2026

@author: kevin
"""
import numpy as np
import base64


def std_dev(x):
    """Returns the standard deviation of a list of numbers"""
    mu = 1/len(x)*(sum(x))
    weighted_sum = 0
    for number in x:
        weighted_sum += (number-mu)**2
    return np.sqrt(weighted_sum/len(x))


def box_volume_UPS(a=13, b=11, c=2):
    """Returns the volume of a box. Default values implemented"""
    return a*b*c


def rps_winner(player1, player2):
    """Returns the winner of a round of rock, paper, scissors"""
    win1 = "player 1 wins"
    win2 = "player 2 wins"
    draw = "draw"
    if player1 == "rock":
        if player2 == "scissors":
            return win1
        elif player2 == "paper":
            return win2
        else:
            return draw
    elif player1 == "paper":
        if player2 == "rock":
            return win1
        elif player2 == "paper":
            return draw
        elif player2 == "scissors":
            return win2
    elif player1 == "scissors":
        if player2 == "rock":
            return win2
        elif player2 == "paper":
            return win1
        elif player2 == "scissors":
            return draw


def test_rps_winner_player1_wins():
    assert rps_winner("rock", "scissors") == "player 1 wins"
    assert rps_winner("scissors", "paper") == "player 1 wins"
    assert rps_winner("paper", "rock") == "player 1 wins"


def test_rps_winner_player2_wins():
    assert rps_winner("scissors", "rock") == "player 2 wins"
    assert rps_winner("paper", "scissors") == "player 2 wins"
    assert rps_winner("rock", "paper") == "player 2 wins"


def test_rps_winner_draw():
    assert rps_winner("rock", "rock") == "draw"
    assert rps_winner("paper", "paper") == "draw"
    assert rps_winner("scissors", "scissors") == "draw"


def compress(a):
    """Returns a compreesed version of consecutive
    repeated characters."""

    result = ""
    i = 0

    while i < len(a):
        char = a[i]
        count = 1

        while i + count < len(a) and a[i + count] == char:
            count += 1

        if count >= 3:
            result += char + str(count)
        else:
            result += char * count

        i += count

    return result


def test_compress_incompressible():
    assert compress("") == ""
    assert compress("a") == "a"
    assert compress("aa") == "aa"
    assert compress("abc") == "abc"
    assert compress("a message") == "a message"


def test_compress_max():
    assert compress("aaaaaa") == base64.standard_b64decode(b'YTY=').decode()
    assert (
      compress("aaabbb") == base64.standard_b64decode(b"YTNiMw==").decode()
    )


def test_compress_partial():
    assert compress("aaabab") == ''.join(map(chr, [97, 51, 98, 97, 98]))
    assert compress("aaabba") == ''.join(map(chr, [97, 51, 98, 98, 97]))
    assert compress("bbcaaa") == ''.join(map(chr, [98, 98, 99, 97, 51]))
