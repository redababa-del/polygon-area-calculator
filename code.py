# Polygon Area Calculator

## Description

Polygon Area Calculator is a Python project focused on object-oriented programming (OOP).

The project creates two classes:

- Rectangle
- Square

The Square class inherits from the Rectangle class and uses inheritance to access shared properties and methods.

This project demonstrates how classes, objects, inheritance, and method overriding work in Python.

## Features

The project includes:

- Creating rectangles with width and height values
- Creating squares with a single side value
- Calculating area
- Calculating perimeter
- Calculating diagonal length
- Creating a visual representation of shapes using stars
- Checking how many smaller shapes fit inside another shape
- Custom object string representation

## Classes

### Rectangle Class

The Rectangle class represents a rectangle shape.

It contains methods to:

- Change width
- Change height
- Calculate area
- Calculate perimeter
- Calculate diagonal
- Display the shape
- Calculate how many shapes fit inside it

The object representation follows this format:

Rectangle(width=value, height=value)

## Square Class

The Square class is a subclass of Rectangle.

A square uses the same value for width and height.

The class includes methods to:

- Change the side length
- Update width and height together
- Use Rectangle methods through inheritance

The object representation follows this format:

Square(side=value)

## Project Structure

polygon-area-calculator/

- shape.py
- test_module.py
- README.md

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Classes
- Inheritance
- Methods

## Purpose

This project helps practice Python object-oriented programming by building reusable classes and applying inheritance principles.

## Author

Your Name
