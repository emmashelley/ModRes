# ModRes
ModRes (Modified Resplan) is a cleaned and enhanced version of the ResPlan dataset, consisting of 8,431 residential floor plans. The dataset has been processed to 
remove any invalid floor plans, geometry errors, and duplicates. As well as the geometry, each floor plan is accompanied by three dual graphs, making it ready for 
use for spatial analysis, Graph Machine Learning (GML) and other applications.

![Floor plan](images/graph-examples-2.png)

## Dual Graphs
Each floor plan in the ModRes dataset is provided with three dual graphs:

1. Adjacency graph: Contains nodes for rooms, and edges showing adjacency between them, either through a door, direct connection, or through a wall
2. Accessibility graph: A graph showing how people can move through a house. Nodes represent rooms and doors, and edges show their connections.
3. Full Graph: Contains nodes for rooms, doors, and windows, with edges representing their adjacency

## Continuous vs Categorical
The measurements within the dataset, like area and perimeter of each of
the rooms, are calculated to two decimal places.
We generate another
version of this dataset, where the features of each node and
graph are not continuous, but categorical. In this representation, each room is given two values, a category for the area
(size), and a category for the perimeter (perimeter). Both
categories take integer values, between 0 and 3, corresponding to small, medium, large, and extra large. The thresholds
for these categories were determined seperately for each
room type, reflecting the fact that typical measurements vary
widely between room types. For instance, a ‘large’ bathroom
is likely to be much smaller than a ‘large’ living room

## File structure
- Geometry
  - 2D
    - Geometry: JSON files for the geometry of each floor plan
    - Images: .png files showing an image of each floor plan
  - 3D
    - Geometry: BREP files for the 3D geometry of each floor plan
    - Apertures: BREP files containing the apertures for each floor plan
- Graphs
  - Accessibility Graphs
    - Categorical: Contains each accessibility graph, with categorical data in the dictionary (See Feature Schema).
      - CSV: nodes.csv, edges.csv, graphs.csv - CSV files for all accessibility graphs
      - JSON: Contains a JSON file for each accessibility graph, each with geometry and colors embedded in the dictionaries, which can be used for visualisation
    - Continuous: Contains each accessibility graph with continuous data in the dictionaries (See Feature Schema).
      - CSV: As above
      - JSON: As above
    - Images: .png file showing an image of each floor plan with its accessibility graph
  - Adjacency Graphs: As above
  - Full graphs: As above

 ## Feature Schema
 Continuous 
 | | Entity Type | CSV file column | Data Type | Units | Allowed Range | Encoding Method  | Source method | Available at inference time |
| :--- |  :--- | :--- | :--- | :--- | :--- | :---  | :--- | :--- |
| **Bedrooms** | Graph | label | Ordinal | - | $0-6$ | Integer encoding | Computed from geometry (number of bedrooms-1) | Yes |
| **Area** | Graph | feat_0 |Continuous | $m^2$ | $0<$ |  - | Computed from geometry | Yes |
| **Net Area** | Graph | feat_1 | Continuous  | $m^2$ | $0<$ |  -  | Computed from geometry | Yes |
| **Perimeter** | Graph | feat_2 |Continuous | $m$ | $0<$ | - | Computed from geometry | Yes |
| **Compactness** | Graph | feat_3| Continuous | Dimensionless | $0-1$ | -  | Isoperimetric quotient | Yes |
| **Unit Type** | Graph | feat_4 - feat_7|Categorical | - | $0-3$ | One-hot |  Given in ResPlan | Yes |
|  | |  |  |  |  | |    |
| **Room type** | Node | label |Categorical | - | $0-6$ | Integer encoding | Given in ResPlan  |Yes |
| **Area** | Node | feat_0 |Continuous | $m^2$  | $0<$ | - |  Computed from geometry | Yes |
| **Perimeter** | Node | feat_1 | Continuous  | $m$ | $0<$ | - | Computed from geometry | Yes |
| **Compactness** | Node | feat_2 | Continuous | Dimensionless | $0-1$ |  - | Isoperimetric quotient | Yes |
|  | |  |  |  |  | |    |
| **Connection type** | Edge | label | Categorical | - | $0-3$ | Integer encoding |  - | Yes |

Categorical
 | | Entity Type | CSV file column | Data Type | Units | Allowed Range | Encoding Method  | Source method | Available at inference time |
| :--- |  :--- | :--- | :--- | :--- | :--- | :---  | :--- | :--- |
| **Bedrooms** | Graph | label | Ordinal | - | $0-6$ | Integer encoding | Computed from geometry (number of bedrooms-1) | Yes |
| **Size** | Graph | feat_0 | Categorical | - | $0-3$ |  Integer encoding | Computed from geometry | Yes |
| **Perimeter** | Graph | feat_1 |Categorical | -| $0-3$ | Integer encoding | Computed from geometry | Yes |
| **Unit Type** | Graph | feat_2 - feat_5|Categorical | Integer encoding | $0-3$ | One-hot |  Given in ResPlan | Yes |
|  | |  |  |  |  | |    |
| **Room type** | Node | label |Categorical | - | $0-6$ | Integer encoding | Given in ResPlan  |Yes |
| **Size** | Node | feat_0 |Categorical | - | $0-3$ | Integer encoding |  Computed from geometry | Yes |
| **Perimeter** | Node | feat_1 | Categorical  | - | $0-3$ | Integer encoding | Computed from geometry | Yes |
|  | |  |  |  |  | |    |
| **Connection type** | Edge | label | Categorical | - | $0-3$ | Integer encoding |  - | Yes |
