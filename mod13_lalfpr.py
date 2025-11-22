"""
This file contains validation functions and unit tests for five inputs:
1. Stock symbol (capitalized, 1-7 alpha characters)
2. Chart type (1 numeric character, 1 or 2)
3. Time series (1 numeric character, 1-4)
4. Start date (YYYY-MM-DD format)
5. End date (YYYY-MM-DD format)
"""

import unittest
from datetime import datetime


# validation functions
def validate_symbol(symbol):
    #checks if symbol is 1-7 uppercase letters
    # check if symbol is a string
    if type(symbol) != str:
        return False
    
    # check if empty
    if symbol == "":
        return False
    
    # check length
    if len(symbol) > 7:
        return False
    
    # check if all letters
    if symbol.isalpha() == False:
        return False
    
    # check if all uppercase
    if symbol.isupper() == False:
        return False
    
    return True


def validate_chart_type(chart_type):
    #checks if chart type is '1' or '2'
    # check if it's a string
    if type(chart_type) != str:
        return False
    
    # check if it's 1 or 2
    if chart_type == '1':
        return True
    elif chart_type == '2':
        return True
    else:
        return False


def validate_time_series(time_series):
    #checks if time series is '1', '2', '3', or '4'
    # check if it's a string
    if type(time_series) != str:
        return False
    
    # check if it's 1, 2, 3, or 4
    if time_series == '1':
        return True
    elif time_series == '2':
        return True
    elif time_series == '3':
        return True
    elif time_series == '4':
        return True
    else:
        return False


def validate_date(date_str):
    #checks if date is in yyyy-mm-dd format
    # check if it's a string
    if type(date_str) != str:
        return False
    
    # check if it has the right length
    if len(date_str) != 10:
        return False
    
    # check if dashes are in right places
    if date_str[4] != '-' or date_str[7] != '-':
        return False
    
    # try to make a date from it
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except:
        return False


# unit tests
class TestInputValidation(unittest.TestCase):
    #tests for the five input validations
    
    def test_symbol(self):
        #test symbol validation
        # valid symbols - uppercase, 1-7 letters
        self.assertTrue(validate_symbol('AAPL'))
        self.assertTrue(validate_symbol('A'))
        self.assertTrue(validate_symbol('ABCDEFG'))
        
        # invalid symbols
        self.assertFalse(validate_symbol('aapl'))  # lowercase
        self.assertFalse(validate_symbol('ABCDEFGH'))  # too long
        self.assertFalse(validate_symbol('AAP1'))  # has number
    
    def test_chart_type(self):
        #test chart type validation
        # valid chart types - 1 or 2
        self.assertTrue(validate_chart_type('1'))
        self.assertTrue(validate_chart_type('2'))
        
        # invalid chart types
        self.assertFalse(validate_chart_type('0'))  # not 1 or 2
        self.assertFalse(validate_chart_type('3'))  # not 1 or 2
        self.assertFalse(validate_chart_type('11'))  # too many characters
    
    def test_time_series(self):
        #test time series validation
        # valid time series - 1, 2, 3, or 4
        self.assertTrue(validate_time_series('1'))
        self.assertTrue(validate_time_series('2'))
        self.assertTrue(validate_time_series('3'))
        self.assertTrue(validate_time_series('4'))
        
        # invalid time series
        self.assertFalse(validate_time_series('0'))  # not 1-4
        self.assertFalse(validate_time_series('5'))  # not 1-4
        self.assertFalse(validate_time_series('12'))  # too many characters
    
    def test_start_date(self):
        #test start date validation
        # valid dates - yyyy-mm-dd format
        self.assertTrue(validate_date('2024-01-01'))
        self.assertTrue(validate_date('2023-12-31'))
        self.assertTrue(validate_date('2020-02-29'))  # leap year
        
        # invalid dates
        self.assertFalse(validate_date('2024-13-01'))  # bad month
        self.assertFalse(validate_date('2024-02-30'))  # bad day
        self.assertFalse(validate_date('01-01-2024'))  # wrong format
    
    def test_end_date(self):
        #test end date validation
        # valid dates - yyyy-mm-dd format
        self.assertTrue(validate_date('2024-12-31'))
        self.assertTrue(validate_date('2024-06-15'))
        self.assertTrue(validate_date('2024-03-31'))
        
        # invalid dates
        self.assertFalse(validate_date('2023-02-29'))  # not leap year
        self.assertFalse(validate_date('2024/12/31'))  # wrong separator
        self.assertFalse(validate_date('2024-1-1'))  # missing zeros


if __name__ == '__main__':
    unittest.main()

