#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 08:31:07 2026

@author: kevin
"""

import math

def square_area(a):
    """Returns the area of a square"""
    return a**2

def pyramid_volume(A, h):
    """Returns the volume of a pyramid"""
    return 1/3*A*h
    
def rectangle_area(a, b):
    """Returns the area of a rectangle"""
    return a*b

def box_volume(a, b, c):
    """Returns the volume of a cubeoid"""
    return a*b*c

def triangle_area(a, b, c):
    """Returns the area of a triangle using Heron's formular"""
    s = (a+b+c)/2
    return math.sqrt(s*(s-a)*(s-b)*(s-c))

def signum(x):
    """Returns the sign of a given number"""
    if x>0:
        return 1
    elif x == 0:
        return 0
    else:
        return -1
    
def seconds2days(n):
    """Returns seconds into days"""
    return n/(86400)

