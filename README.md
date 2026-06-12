# Polygon Area Calculator

## Description

Polygon Area Calculator is a Python project focused on Object-Oriented Programming (OOP).

The project creates two main classes:

- Rectangle
- Square

The Square class inherits from the Rectangle class and uses inheritance to share properties and methods.

This project demonstrates the use of classes, objects, inheritance, and method overriding in Python.

## Features

- Create Rectangle objects with width and height
- Create Square objects with a single side value
- Calculate area
- Calculate perimeter
- Calculate diagonal
- Display shapes using `*`
- Calculate how many smaller shapes fit inside another shape
- Provide custom string representations for objects

## Classes

### Rectangle

The Rectangle class represents a rectangle shape.

It includes methods for:

- Setting width
- Setting height
- Calculating area
- Calculating perimeter
- Calculating diagonal
- Displaying the shape
- Finding how many shapes fit inside another shape

String representation:

Rectangle(width=value, height=value)

### Square

The Square class is a subclass of Rectangle.

A Square uses the same value for width and height.

It includes methods for:

- Setting the side length
- Updating width and height together
- Using Rectangle methods through inheritance

String representation:

Square(side=value)

## Project Structure

polygon-area-calculator/

- shape.py
- test_module.py
- README.md

## Technologies Used

- Python
- Object-Oriented Programming
- Classes
- Inheritance

## Purpose

This project was created to practice Python OOP concepts by building reusable classes and applying inheritance between different shapes.

## Author

Reda BABA
