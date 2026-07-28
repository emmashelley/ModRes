#DEPENDENCIES
import json
from topologicpy.Vertex import Vertex
from topologicpy.Face import Face
from topologicpy.Wire import Wire
from topologicpy.Topology import Topology
from topologicpy.Cluster import Cluster
from topologicpy.Graph import Graph
from topologicpy.Dictionary import Dictionary
import plotly.graph_objects as go

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

#IMPORT GEOMETRY
def import_geometry(idx):
    path = BASE_DIR / "Geometry" / "Geometry" / f"geometry_{idx:04d}.json"
    with open(path, "r") as f:
        data = json.load(f)

    geometry = {}
    for room_type, polygons in data.items():
        faces = []
        for polygon in polygons:
            vertices = [Vertex.ByCoordinates(*p) for p in polygon]
            face = Face.ByVertices(vertices)
            if face is None:
                #print(polygon)
                w = Wire.ByVertices(vertices)
                w = Wire.RemoveCollinearEdges(w)
                #Topology.Show(w)
                
                ty = Topology.TypeAsString(w)
                if ty == 'Wire':
                    vert = Wire.Vertices(w)
                    clean_v = []
                    for v in vert:
                        d = Vertex.Degree(v, hostTopology=w)
                        if d>1:
                            clean_v.append(v)
                if ty == 'Cluster':
                    clean_v = []
                    wires = Cluster.Wires(w)
                    for w in wires:
                        vert = Wire.Vertices(w)
                        clean_v = []
                        for v in vert:
                            d = Vertex.Degree(v, hostTopology=w)
                            if d>1:
                                clean_v.append(v)
                wv = Wire.ByVertices(clean_v)
                face = Face.ByWire(wv)
                v = Vertex.ByCoordinates(130, 150)
                #Topology.Show(wv, backgroundColor='white')
            faces.append(face)
        geometry[room_type] = faces

    return geometry


#FULL HOUSE
def full_plan_json(idx):
    geometry = import_geometry(idx)
    house = []
    for f in geometry['living']:
        d = Dictionary.ByKeyValue(key='color', value='#eee9e9')
        Topology.SetDictionary(f, d)
        house.append(f)
    for f in geometry['bedroom']:
        d1 = Dictionary.ByKeyValue(key='color', value='#a6e3cf')
        Topology.SetDictionary(f, d1)
        house.append(f)
    for f in geometry['bathroom']:
        d2 = Dictionary.ByKeyValue(key='color', value='#ffd8a8')
        Topology.SetDictionary(f, d2)
        house.append(f)
    for f in geometry['kitchen']:
        d3 = Dictionary.ByKeyValue(key='color', value='#bfdff6')
        Topology.SetDictionary(f, d3)
        house.append(f)
    for f in geometry['wall']:
        d4 = Dictionary.ByKeyValue(key='color', value='#f9e364')
        Topology.SetDictionary(f, d4)
        house.append(f)
    for f in geometry['door']:
        d5 = Dictionary.ByKeyValue(key='color', value='#f76262')
        Topology.SetDictionary(f, d5)
        house.append(f)
    for f in geometry['front_door']:
        d6 = Dictionary.ByKeyValue(key='color', value='#9e5353')
        Topology.SetDictionary(f, d6)
        house.append(f)
    for f in geometry['window']:
        d7 = Dictionary.ByKeyValue(key='color', value='#b7ffb7')
        Topology.SetDictionary(f, d7)
        house.append(f)

    return house

#PLOT GEOMETRY
def plot_geometry(idx):
    all_rooms = full_plan_json(idx) # whole floorplan for visualisation purposes
    clust = Cluster.ByTopologies(all_rooms)
    cent = Topology.Centroid(clust)
    box = Face.Rectangle(cent, width=35, length=30)
    box = Face.Wire(box)
    bv = Wire.Vertices(box)
    for v in bv:
        d = Topology.Dictionary(v)
        d = Dictionary.SetValueAtKey(d, key='vertex_size', value=0.1)
        Topology.SetDictionary(v, d)
    fig = Topology.Show(all_rooms, box, backgroundColor='white', faceColorKey='color', faceOpacity=1,
                 edgeColorKey='edge_color', edgeWidthKey='width', vertexColorKey='vertex_color', vertexSizeKey='vertex_size',
                 projection='orthographic', camera=[0,0,4], material='chalk', showFigure=False)
    
    #add legend
    legend_items = {'Living Room': '#eee9e9', 'Bedroom': '#a6e3cf', 'Bathroom': '#ffd8a8',
        'Kitchen': '#bfdddb', 'Window': '#b7ffb7', 'Door': '#f76262', 'Front Door': '#9e5353', 'Wall':'#f9e364'}
    for room_name, room_color in legend_items.items():
        fig.add_trace(go.Scatter3d(
            x=[None], y=[None], z=[None], 
            mode='markers',
            marker=dict(size=10, color=room_color, symbol='square'),
            legendgroup='Rooms',     
            legendgrouptitle_text='Rooms', 
            name=room_name
        ))

    #zoom view out
    fig.update_layout(
    scene=dict(xaxis=dict(range=[cent.X() - 25, cent.X() + 25]),
        yaxis=dict(range=[cent.Y() - 25, cent.Y() + 25]),
        zaxis=dict(range=[-10, 10]),
        aspectmode="data"),
        showlegend=True,
        legend=dict(
            x=0.8,      
            y=0.9,       
            xanchor='left',
            yanchor='top',
            font=dict(size=16)
        )
    )
    return fig

#PLOT FULL GRAPH
def plot_full_graph(idx):
    path_in = BASE_DIR / "Graphs" / "Full Graphs" / "Continuous" / "JSON" / f"full_graph_{idx:04d}.json"
    G = Graph.ByJSONPath(path_in)
    all_rooms = full_plan_json(idx) # whole floorplan for visualisation purposes
    clust = Cluster.ByTopologies(all_rooms)
    cent = Topology.Centroid(clust)
    box = Face.Rectangle(cent, width=35, length=30)
    box = Face.Wire(box)
    bv = Wire.Vertices(box)
    for v in bv:
        d = Topology.Dictionary(v)
        d = Dictionary.SetValueAtKey(d, key='vertex_size', value=0.1)
        Topology.SetDictionary(v, d)
    fig = Topology.Show(all_rooms, G, box, backgroundColor='white', faceColorKey='color', faceOpacity=1,
                 edgeColorKey='edge_color', edgeWidthKey='width', vertexColorKey='vertex_color', vertexSizeKey='vertex_size',
                 projection='orthographic', camera=[0,0,4], material='chalk', flatShading=True, showFigure=False)
    
    #add legend
    legend_items = {'Living Room': '#eee9e9', 'Bedroom': '#a6e3cf', 'Bathroom': '#ffd8a8',
        'Kitchen': '#bfdddb', 'Window': '#b7ffb7', 'Door': '#f76262', 'Front Door': '#9e5353', 'Wall':'#f9e364'}
    edge_items = {'Door': 'red', 'Passage': 'blue', 'Wall': 'black', 'Window': 'green'}
    for room_name, room_color in legend_items.items():
        fig.add_trace(go.Scatter3d(
            x=[None], y=[None], z=[None], 
            mode='markers',
            marker=dict(size=10, color=room_color, symbol='square'),
            legendgroup='Rooms',     
            legendgrouptitle_text='Rooms', 
            name=room_name
        ))
    for name, color in edge_items.items():
        fig.add_trace(go.Scatter3d(
            x=[None], y=[None], z=[None],
            mode='lines',
            line=dict(color=color, width=4),
            legendgroup='Edges',              
            legendgrouptitle_text='Graph edges', # Header for the lines
            name=f"{name}"                
        ))

    #zoom view out
    fig.update_layout(
    scene=dict(xaxis=dict(range=[cent.X() - 25, cent.X() + 25]),
        yaxis=dict(range=[cent.Y() - 25, cent.Y() + 25]),
        zaxis=dict(range=[-10, 10]),
        aspectmode="data"),
        showlegend=True,
        legend=dict(
            x=0.8,      
            y=0.9,       
            xanchor='left',
            yanchor='top',
            font=dict(size=16)
        )
    )
    return fig

#PLOT ADJACENCY GRAPH
def plot_adjacency_graph(idx):
    path = BASE_DIR / "Graphs" / "Adjacency Graphs" / "Continuous" / "JSON" / f"adjacency_graph_{idx:04d}.json"
    G = Graph.ByJSONPath(path)
    #G = adjacency_graph(idx)
    all_rooms = full_plan_json(idx) # whole floorplan for visualisation purposes
    clust = Cluster.ByTopologies(all_rooms)
    cent = Topology.Centroid(clust)
    box = Face.Rectangle(cent, width=35, length=30)
    box = Face.Wire(box)
    bv = Wire.Vertices(box)
    for v in bv:
        d = Topology.Dictionary(v)
        d = Dictionary.SetValueAtKey(d, key='vertex_size', value=0.1)
        Topology.SetDictionary(v, d)
    fig = Topology.Show(all_rooms, G, box, backgroundColor='white', faceColorKey='color', faceOpacity=1,
                 edgeColorKey='edge_color', edgeWidthKey='width', vertexColorKey='vertex_color', vertexSizeKey='vertex_size',
                 projection='orthographic', camera=[0,0,4], material='chalk', showFigure=False)
    
    #add legend
    legend_items = {'Living Room': '#eee9e9', 'Bedroom': '#a6e3cf', 'Bathroom': '#ffd8a8',
        'Kitchen': '#bfdddb', 'Window': '#b7ffb7', 'Door': '#f76262', 'Front Door': '#9e5353', 'Wall':'#f9e364'}
    edge_items = {'Door': 'red', 'Passage': 'blue', 'Wall': 'black'}
    for room_name, room_color in legend_items.items():
        fig.add_trace(go.Scatter3d(
            x=[None], y=[None], z=[None], 
            mode='markers',
            marker=dict(size=10, color=room_color, symbol='square'),
            legendgroup='Rooms',     
            legendgrouptitle_text='Rooms', 
            name=room_name
        ))
    for name, color in edge_items.items():
        fig.add_trace(go.Scatter3d(
            x=[None], y=[None], z=[None],
            mode='lines',
            line=dict(color=color, width=4),
            legendgroup='Edges',              
            legendgrouptitle_text='Graph edges', # Header for the lines
            name=f"{name}"                
        ))

    #zoom view out
    fig.update_layout(
    scene=dict(xaxis=dict(range=[cent.X() - 25, cent.X() + 25]),
        yaxis=dict(range=[cent.Y() - 25, cent.Y() + 25]),
        zaxis=dict(range=[-10, 10]),
        aspectmode="data"),
        showlegend=True,
        legend=dict(
            x=0.8,      
            y=0.9,       
            xanchor='left',
            yanchor='top',
            font=dict(size=16)
        )
    )
    return fig

#PLOT ACCESSIBILITY GRAPH
def plot_access_graph(idx):
    path = BASE_DIR / "Graphs" / "Accessibility Graphs" / "Continuous" / "JSON" / f"accessibility_graph_{idx:04d}.json"
    G = Graph.ByJSONPath(path)
    all_rooms = full_plan_json(idx) # whole floorplan for visualisation purposes
    clust = Cluster.ByTopologies(all_rooms)
    cent = Topology.Centroid(clust)
    box = Face.Rectangle(cent, width=35, length=30)
    box = Face.Wire(box)
    bv = Wire.Vertices(box)
    for v in bv:
        d = Topology.Dictionary(v)
        d = Dictionary.SetValueAtKey(d, key='vertex_size', value=0.1)
        Topology.SetDictionary(v, d)
    fig = Topology.Show(all_rooms, G, box, backgroundColor='white', faceColorKey='color', faceOpacity=1,
                 edgeColorKey='edge_color', edgeWidthKey='width', vertexColorKey='vertex_color', vertexSizeKey='vertex_size',
                 projection='orthographic', camera=[0,0,4], material='chalk', showFigure=False)
    
    #add legend
    legend_items = {'Living Room': '#eee9e9', 'Bedroom': '#a6e3cf', 'Bathroom': '#ffd8a8',
        'Kitchen': '#bfdddb', 'Window': '#b7ffb7', 'Door': '#f76262', 'Front Door': '#9e5353', 'Wall':'#f9e364'}
    edge_items = {'Door': 'red', 'Passage': 'blue'}
    for room_name, room_color in legend_items.items():
        fig.add_trace(go.Scatter3d(
            x=[None], y=[None], z=[None], 
            mode='markers',
            marker=dict(size=10, color=room_color, symbol='square'),
            legendgroup='Rooms',     
            legendgrouptitle_text='Rooms', 
            name=room_name
        ))
    for name, color in edge_items.items():
        fig.add_trace(go.Scatter3d(
            x=[None], y=[None], z=[None],
            mode='lines',
            line=dict(color=color, width=4),
            legendgroup='Edges',              
            legendgrouptitle_text='Graph edges', # Header for the lines
            name=f"{name}"                
        ))

    #zoom view out
    fig.update_layout(
    scene=dict(xaxis=dict(range=[cent.X() - 25, cent.X() + 25]),
        yaxis=dict(range=[cent.Y() - 25, cent.Y() + 25]),
        zaxis=dict(range=[-10, 10]),
        aspectmode="data"),
        showlegend=True,
        legend=dict(
            x=0.8,      
            y=0.9,       
            xanchor='left',
            yanchor='top',
            font=dict(size=16)
        )
    )
    return fig

