#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 09:05:44 2026

@author: kevin
"""
import math


def degree(x):
    """Returns the conversion from radians to degrees"""
    return x * 360 / (2 * math.pi)


def range_squared(n):
    """Returns all numbers up to n-1 as squared values"""
    squares = []
    for i in range(n):
        squares.append(i**2)
    return squares


def count(element, seq):
    """Returns the number of occurences of a specified element in a specified
    sequence"""
    counter = 0
    for occurence in seq:
        if element == occurence:
            counter += 1
    return counter


def min_max(xs):
    """Returns a tuple containing the minimum and maximum
    values contained in the sequence"""
    xmin = min(xs)
    xmax = max(xs)
    return (xmin, xmax)
