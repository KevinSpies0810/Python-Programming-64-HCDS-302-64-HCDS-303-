#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 14:44:18 2026

@author: kevin
"""
import math
import urllib.request


def mean(xs):
    """Returns the mean of a sequence of numbers."""
    return 1 / len(xs) * sum(xs)


def seq_sqrt(xs):
    """Returns a list of squareroots of the original list."""
    return [math.sqrt(item) for item in xs]


def line_averages(filename):
    """Returns the averages of every line in the file as a list."""
    averages = []
    with open(filename) as data:
        for line in data:
            numbers = [float(x) for x in line.strip().split(",")]
            averages.append(mean(numbers))
    return averages


def noaa_string(location="EDDH"):
    """Fetch from the Internet and return the current NOAA METAR
    weather observation data for `location` as a string.

    `location` needs to be the 4-letter ICAO airport code.

    If no `location` is provided, EDDH for Hamburg is chosen.

    Examples are:
    - "EDDH" for Hamburg airport (Germany)
    - "KJFK" for John F Kennedy airport (US)
    - "EGHI" for Southampton airport (UK)
    """

    # compose correct URL
    url = (
        "http://tgftp.nws.noaa.gov/data/observations/metar/decoded/"
        + location.upper()
        + ".TXT"
    )

    # read web page from URL as one long string
    noaa_data_string = urllib.request.urlopen(url).read().decode("utf-8")

    # and return
    return noaa_data_string


def noaa_temperature(s):
    """Returns the temperature contained
    in noaa_string for a given airport."""
    start = s.find("Temperature:")
    end = s.find("Dew Point:")
    temperature = s[start:end]
    return int(temperature.split("(")[1].split(" C")[0])
