# Central linter retry
# Testing centralized Python auto-linter
import os
import sys
import json

def greet( name ):
    unused_variable = 100
    message="Hello "+name
    print( message )

def calculate_sum(a,b):
    result=a+b
    unused_value = 500
    return result

def main():
    greet( "Faizan" )
    total=calculate_sum(10,20)
    print( "Total:",total )

if __name__ == "__main__":
    main()
