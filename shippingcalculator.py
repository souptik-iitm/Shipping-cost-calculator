#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 22:42:46 2025

@author: souptikpramanik
"""
# Of course. Here is another practical problem that uses if/elif/else 
# logic without needing a function.
# The Problem
# You are building a small part of an e-commerce system that calculates 
# shipping costs based on the total weight of a customer's order.
# Write a Python script that asks the user for the total weight of 
# their package in kilograms (kg). The script should then calculate 
# and print the shipping cost based on these rules:
# Lightweight (up to 2 kg): Shipping cost is ₹100
# Standard (over 2 kg up to 5 kg): Shipping cost is ₹250
# Heavy (over 5 kg up to 10 kg): Shipping cost is ₹500
# Very Heavy (over 10 kg): Shipping cost is ₹800
# The script must handle invalid inputs, such as text or negative numbers, 
#and display a user-friendly error message.

#shipping_cost_calculator

product_weight_str = input("Enter the product weight in kg: ")

product_weight_int = int(product_weight_str)

if product_weight_int < 0:
    print("input error!!! , Please enter a valid number!")
    print("Thank you for shopping with us!")

elif product_weight_int <= 2:
    print("Your Product is lightweight,Shipping cost is ₹100 ")
    print("Thank you for shopping with us!")
    
elif product_weight_int <= 5:
    print("Your Product is Standard,Shipping cost is ₹250 ")
    print("Thank you for shopping with us!")
    
elif product_weight_int <= 10:
    print("Your Product is Heavy,Shipping cost is ₹500")
    print("Thank you for shopping with us!")
    
if product_weight_int > 10:
    print("Your Product is very heavy,Shipping cost is ₹800")
    print("Thank you for shopping with us!")
    
else:
    print("Thank you for shopping with us!")
    
    
    
    
    
    
    

    
    
    
    
    
    