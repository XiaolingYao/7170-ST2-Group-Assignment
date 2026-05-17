Algorithm Explorer

Software Technology 2 (7170-ST2) Group Assignment
University of Canberra

Group Members
u3282079 - Jessie
u3272251 - Ling
u------- - Gurleen

Project Description

Algorithm Explorer is an interactive PyGame application designed to demonstrate data structures, algorithms, and puzzle challenges through visualisation and animation.

The application consists of three phases:

Phase 1 – Data Structures

Stack
Queue
Singly Linked List
Doubly Linked List
Binary Search Tree (BST)

Phase 2 – Algorithm Visualisation

Sorting Algorithms
Graph Traversal
Heap Visualisation

Phase 3 – Puzzle Challenges

Pathfinding Puzzle
Event Queue Simulator
Dynamic Programming Grid Puzzle
Project Structure

project_root/

main.py
layout.py
modules/
Phase1/
Phase2/
Phase3/
tests/
.github/workflows/
.gitignore
Requirements
Python 3.12
PyGame

Install dependencies:

pip install pygame

Running the Application

Run:

python main.py

Controls
Mouse click: interact with buttons and objects
ESC: return to previous menu
Window close button: exit application
Testing

Unit tests are located in the tests folder.

Run manually:

python -m unittest discover -s tests -p "test_*.py"

GitHub Actions CI is configured to automatically run unit tests on:

Push
Pull Request
Notes

The application automatically runs tests for all modules when first launched.
