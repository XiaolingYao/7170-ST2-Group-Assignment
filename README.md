# Algorithm Explorer

**Software Technology 2 (7170-ST2) Group Assignment**  
University of Canberra  

## Group Members
- u3282079 - Jessie
- u3272251 - Ling
- u3257410 - Gurleen

## Project Description

Algorithm Explorer is an interactive PyGame application designed to demonstrate data structures, algorithms, and puzzle challenges through visualisation and animation.

## The application consists of three phases

### Phase 1 – Data Structures - Grey
- Stack
- Queue
- Singly Linked List
- Doubly Linked List
- Binary Search Tree (BST)

### Phase 2 – Algorithm Visualisation - Purple
- Sorting Algorithms
- Graph Traversal
- Heap Visualisation

### Phase 3 – Puzzle Challenges - Blue
- Pathfinding Puzzle
- Event Queue Simulator
- Dynamic Programming Grid Puzzle

## Project Structure

```text
project_root/
├── ST2_Group Assignment Report.pdf
├── main.py
├── layout.py
├── modules/
│   ├── Phase1/
│   ├── Phase2/
│   └── Phase3/
├── tests/
├── .github/workflows/
└── .gitignore
```

## Requirements

- Python 3.12
- PyGame

Install dependencies:

```bash
pip install pygame
```

## Testing

Unit tests are located in the `tests` folder.

GitHub Actions CI is configured to automatically run unit tests on:
- Push
- Pull Request

The application also automatically runs tests for all modules when first launched.
