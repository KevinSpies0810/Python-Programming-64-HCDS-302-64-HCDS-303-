#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 14:22:37 2026

@author: kevin
"""
import numpy as np


def distance(a, b):
    """Returns the distance between two numbers"""
    if b >= a:
        return b-a
    else:
        return a-b


def geometric_mean2(a, b):
    """Returns the geometric mean of two numbers"""
    return np.sqrt(a*b)


def geometric_mean(xs):
    """Returns the geometric mean of a list of numbers"""
    product = 1
    for item in xs:
        product *= item
    return product**(1/len(xs))


def wc(filename):
    """Returns the number of words in a file"""
    with open(filename) as file:
        data = file.read().split()
    return len(data)


def powers(n, k):
    """Returns the list n^0 up to n^(k+1)"""
    powers = []
    for i in range(0, k+1):
        powers.append(n**i)
    return powers
