#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 12:52:26 2026

@author: kevin
"""


def count_vowels(s):
    """Returns the number of times any vowel shows up"""
    vowels = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
    counter = 0
    for character in s:
        if character in vowels:
            counter += 1
    return counter


def count_chars(s):
    """Returns a dictionary containing the used characters and
    their number of appearance"""
    characters = {}
    for character in s:
        if character not in characters:
            characters[character] = 1
        else:
            characters[character] += 1
    return characters


def count_sub_in_file(filename, s):
    """Returns the number of times the substring s shows up in
    the file"""
    try:
        with open(filename, encoding="utf-8") as file:
            data = file.read()
        return data.count(s)
    except FileNotFoundError:
        return -1


def traffic_light(load):
    """Returns red, green or amber depending on the value of load"""
    if load < 0.7:
        return "green"
    elif 0.7 <= load < 0.9:
        return "amber"
    elif 0.9 <= load:
        return "red"
