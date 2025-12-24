import argparse
import os
from pathlib import Path
import math


def generateMct2():

    L_x, L_y, L_z = 1.0, 1.0, 1.0               # Dimensions of main concrete cube
    div_x, div_y, div_z = 10, 10, 10              # Number of cells along X, Y, Z axes
    

    dx = L_x / div_x                            # Spacing of cells along X axis
    dy = L_y / div_y                            # Spacing of cells along Y axis
    dz = L_z / div_z                            # Spacing of cells along Z axis
    
    nodes_x = div_x + 1                         # Number of nodes along X axis
    nodes_y = div_y + 1                         # Number of nodes along Y axis
    nodes_z = div_z + 1                         # Number of nodes along Z axis
    
    script = []
    

    script.append("*UNIT")
    script.append(" KGF, M, KCAL, C")
    
    script.append(" ")
    script.append("*REBAR-MATL-CODE")
    script.append(" ASTM(RC), Grade 60, ASTM(RC), Grade 60") 
    
    script.append(" ")
    script.append("*NODE")
    script.append(";Nodes for Main Concrete Cube")
    Bottom_ConcreteID={}    
    for k in range(nodes_z):
        for j in range(nodes_y):
            for i in range(nodes_x):

                node_id = 1 + i + j * nodes_x + k * (nodes_x * nodes_y)
                x = i * dx
                y = j * dy
                z = k * dz
                script.append(f"{node_id}, {x:.3f}, {y:.3f}, {z:.3f}")
                if k==0:
                    Bottom_ConcreteID[node_id]=(x,y,z)
    script.append(" ")
    concrete_node_max=node_id
    script.append(" ")
###############################################################################################################        
    # # Lean Concrete Layer Nodes
    # lean_concrete_nodes = {}
    # lean_ext = 0.100  # Extension beyond concrete cube (100mm)
    
    # # Helper function to add a lean concrete node
    # def add_lean_node(nid, x, y, z):
    #     lean_concrete_nodes[nid] = (x, y, z)
    #     script.append(f"{nid}, {x:.3f}, {y:.3f}, {z:.3f}")
    #     return nid
    # bt_lot1 = node_id + 1  # Min Node_Id for bottom lean concrete (for constraints)
    # # Bottom Layer of Lean Concrete (z = -0.100)
    # script.append(";Nodes for Bottom Layer of Lean Concrete")
    # z = -lean_ext
    # for i in range(nodes_y + 2):
    #     y = -lean_ext if i == 0 else (L_y + lean_ext if i == nodes_y + 1 else (i - 1) * dy)
    #     for j in range(nodes_x + 2):
    #         node_id += 1
    #         x = -lean_ext if j == 0 else (L_x + lean_ext if j == nodes_x + 1 else (j - 1) * dx)
    #         add_lean_node(node_id, x, y, z)
    # bt_lot2 = node_id  # Max Node_Id for bottom lean concrete (for constraints)
    
    # script.append(" ")
    # script.append(" ")
    
    # # Top Layer of Lean Concrete (z = 0.000)
    # # Includes: perimeter nodes (-0.100 and L+0.100 edges) + maps to concrete cube bottom nodes
    # script.append(";Nodes for Top Layer of Lean Concrete")
    # z = 0.000
    
    # # Front edge (y = -0.100): left corner + interior + right corner
    # for j in range(nodes_x + 2):
    #     node_id += 1
    #     x = -lean_ext if j == 0 else (L_x + lean_ext if j == nodes_x + 1 else (j - 1) * dx)
    #     add_lean_node(node_id, x, -lean_ext, z)
    
    # # Map bottom concrete nodes (z=0) to lean concrete layer (no new script entries)
    # for nid in range(1, nodes_x * nodes_y + 1):
    #     lean_concrete_nodes[nid] = Bottom_ConcreteID[nid]
    
    # # Left and right edge columns for interior Y positions
    # script.append("; Left and right edge columns")
    # for j in range(nodes_y):
    #     y = j * dy
    #     for x_val in (-lean_ext, L_x + lean_ext):
    #         node_id += 1
    #         add_lean_node(node_id, x_val, y, z)
    
    # # Rear edge (y = L_y + 0.100): left corner + interior + right corner
    # script.append("; Rear edge of top lean concrete layer")
    # for j in range(nodes_x + 2):
    #     node_id += 1
    #     x = -lean_ext if j == 0 else (L_x + lean_ext if j == nodes_x + 1 else (j - 1) * dx)
    #     add_lean_node(node_id, x, L_y + lean_ext, z)
    
    # max_Lean_Node_ID = node_id
    
###############################################################################################################        
    # Collect Soil node coordinates
    # lean_thk=0.1                           # Thickness of lean concrete layer for testing (3 layers: Concrete+Lean+Soil)
    lean_thk=0.0                           # Thickness of lean concrete layer (2 layers: Concrete+Soil)
    if lean_thk>0: 
        nb_lean_grids=1                     # Number of lean concrete grids (only 1 grid is needed)
        lean_ext = 0.100                # Extension beyond concrete cube (100mm)
    else: 
        nb_lean_grids=0      
        lean_ext = 0.0
    Rscxy=3                                # Ratio_Soil_CubeXY = Soil Width / Lean Concrete Width (along X, Y axes)
    Lscx=(L_x+2*lean_thk)*(Rscxy-1)/2
    Lscy=(L_y+2*lean_thk)*(Rscxy-1)/2
    ratio=2                                # Ratio of spacing of nodes of soil layer beyond the concrete cube to spacing of typical nodes of concrete cube (X and Y axes)
    div_xs=math.floor(Lscx/(ratio*dx))     # Number of cells of soil layer along X axis outside the concrete cube
    div_ys=math.floor(Lscy/(ratio*dy))     # Number of cells of soil layer along Y axis outside the concrete cube
    nodes_xs=div_xs+1                      # Number of nodes of soil layer along X axis outside the concrete cube
    nodes_ys=div_ys+1                      # Number of nodes of soil layer along Y axis outside the concrete cube

    dxs=Lscx/div_xs                        # Spacing of nodes of soil layer along X axis outside the concrete cube
    dys=Lscy/div_ys                        # Spacing of nodes of soil layer along Y axis outside the concrete cube

    Rsz=2                                  # Ratio_Soil_CubeZ = Soil height / Concrete cube height (along Z axis)
    Lsz = L_z*Rsz                          # Soil height
    div_zs=math.floor(Lsz/(ratio*dz))      # Number of cells of soil layer along Z axis 
    nodes_zs=div_zs+1                      # Number of nodes of soil layer along Z axis   
    dzs=Lsz/div_zs                         # Spacing of nodes of soil layer along Z axis
    
    Soil_nodes = {}
    Soil_nodes1 = node_id + 1              # Minimum Node_Id for bottom soil layer for Constrain / Support
    # Generate Bottom Layer nodes of Soil
    script.append(";Nodes for Soil layers (except top layer inner region which shares with lean concrete)")    
    z0 = -lean_thk - Lsz                      # Bottom most nodes of soil layer (-0.1m means the thickness of Lean concrete layer)
    
    # Generate all soil layers EXCEPT the top layer (which will be handled separately)
    for k in range(nodes_zs - 1):          # Exclude top layer (k = nodes_zs - 1)
        z = z0 + k * dzs
        for i in range(2*div_ys + nodes_y + 2*nb_lean_grids):
            if i < div_ys:
                # Left outer region: from -Lscy-lean_thk to just before -lean_thk
                y = -Lscy - lean_thk + i * dys
            elif i < div_ys + nodes_y + 2*nb_lean_grids:
                # Inner region: aligned with lean concrete (-lean_thk to L_y + lean_thk)
                inner_i = i - div_ys
                if inner_i == 0:
                    y = -lean_thk
                elif inner_i == nodes_y + nb_lean_grids:
                    y = L_y + lean_thk
                else:
                    y = (inner_i - nb_lean_grids) * dy
            else:
                # Right outer region: from just after L_y+lean_thk to L_y + Lscy + lean_thk
                y = L_y + lean_thk + (i - div_ys - nodes_y - 2*nb_lean_grids + 1) * dys

            for j in range(2*div_xs + nodes_x + 2*nb_lean_grids):
                if j < div_xs:
                    # Front outer region: from -Lscx-lean_thk to just before -lean_thk
                    x = -Lscx - lean_thk + j * dxs
                elif j < div_xs + nodes_x + 2*nb_lean_grids:
                    # Inner region: aligned with lean concrete (-lean_thk to L_x + lean_thk)
                    inner_j = j - div_xs
                    if inner_j == 0:
                        x = -lean_thk
                    elif inner_j == nodes_x + nb_lean_grids:
                        x = L_x + lean_thk
                    else:
                        x = (inner_j - nb_lean_grids) * dx
                else:
                    # Back outer region: from just after L_x+lean_thk to L_x + Lscx + lean_thk
                    x = L_x + lean_thk + (j - div_xs - nodes_x - 2*nb_lean_grids + 1) * dxs
                
                node_id += 1 
                Soil_nodes[node_id] = (x, y, z)
                script.append(f"{node_id}, {x:.3f}, {y:.3f}, {z:.3f}")
        if k==0:
            Soil_nodes2 = node_id
        else:
            continue
    
    # Generate TOP layer of soil (z = -lean_thk)
    # Inner region: map to concrete/lean bottom layer nodes
    # Outer regions: generate new nodes
    script.append("; Top layer of Soil (inner region mapped to Concrete/Lean bottom, outer regions are new)")
    z = -lean_thk  # Top of soil = bottom of lean concrete (or concrete when lean_thk=0)
    
    # Use same loop ranges as lower layers for consistent grid dimensions
    for i in range(2*div_ys + nodes_y + 2*nb_lean_grids):
        if i < div_ys:
            # Left outer region: from -Lscy-lean_thk to just before -lean_thk
            y = -Lscy - lean_thk + i * dys
            is_outer_y = True
            inner_i = None
        elif i < div_ys + nodes_y + 2*nb_lean_grids:
            # Inner region: aligned with concrete/lean (-lean_thk to L_y + lean_thk)
            inner_i = i - div_ys
            if inner_i == 0:
                y = -lean_thk
            elif inner_i == nodes_y + nb_lean_grids:
                y = L_y + lean_thk
            else:
                y = (inner_i - nb_lean_grids) * dy
            is_outer_y = False
        else:
            # Right outer region: from just after L_y+lean_thk to L_y + Lscy + lean_thk
            y = L_y + lean_thk + (i - div_ys - nodes_y - 2*nb_lean_grids + 1) * dys
            is_outer_y = True
            inner_i = None

        for j in range(2*div_xs + nodes_x + 2*nb_lean_grids):
            if j < div_xs:
                # Front outer region: from -Lscx-lean_thk to just before -lean_thk
                x = -Lscx - lean_thk + j * dxs
                is_outer_x = True
                inner_j = None
            elif j < div_xs + nodes_x + 2*nb_lean_grids:
                # Inner region: aligned with concrete/lean (-lean_thk to L_x + lean_thk)
                inner_j = j - div_xs
                if inner_j == 0:
                    x = -lean_thk
                elif inner_j == nodes_x + nb_lean_grids:
                    x = L_x + lean_thk
                else:
                    x = (inner_j - nb_lean_grids) * dx
                is_outer_x = False
            else:
                # Back outer region: from just after L_x+lean_thk to L_x + Lscx + lean_thk
                x = L_x + lean_thk + (j - div_xs - nodes_x - 2*nb_lean_grids + 1) * dxs
                is_outer_x = True
                inner_j = None
            
            # Check if this is in the inner region (covered by concrete/lean concrete)
            if not is_outer_x and not is_outer_y:
                if nb_lean_grids == 0:
                    # When no lean concrete, inner region matches concrete cube bottom
                    # inner_i and inner_j range from 0 to nodes_x/nodes_y (inclusive)
                    # But concrete cube only has inner_i, inner_j from 1 to nodes_x/nodes_y
                    # (since inner_i=0 means x/y=-lean_thk=0, which IS the first concrete node)
                    
                    # Concrete bottom nodes are numbered: 1 + col + row * nodes_x
                    # where col = 0 to nodes_x-1, row = 0 to nodes_y-1
                    # inner_j corresponds to col (0-indexed), inner_i corresponds to row (0-indexed)
                    
                    if inner_i >= 0 and inner_i < nodes_y and inner_j >= 0 and inner_j < nodes_x:
                        # This maps directly to a concrete cube bottom node
                        existing_node_id = 1 + inner_j + inner_i * nodes_x
                        Soil_nodes[existing_node_id] = Bottom_ConcreteID[existing_node_id]
                        # Don't add to script - node already exists
                    else:
                        # Edge nodes beyond concrete cube (shouldn't happen when lean_thk=0)
                        node_id += 1 
                        Soil_nodes[node_id] = (x, y, z)
                        script.append(f"{node_id}, {x:.3f}, {y:.3f}, {z:.3f}")
                else:
                    # Map to lean concrete bottom layer node
                    lean_node_id = (concrete_node_max + 1) + inner_j + inner_i * (nodes_x + 2*nb_lean_grids)
                    Soil_nodes[lean_node_id] = (x, y, z)
                    # Don't add to script for mapped nodes - they already exist
            else:
                # Generate new node for outer region
                node_id += 1 
                Soil_nodes[node_id] = (x, y, z)
                script.append(f"{node_id}, {x:.3f}, {y:.3f}, {z:.3f}")
    
    script.append(" ")
    script.append(" ")  
    max_Soil_Node_ID = node_id
############################################################################################################
############################################################################################################        
    script.append(" ")
    script.append(" ")
    script.append("*ELEMENT")
    script.append("; iEL, TYPE, iMAT, iPRO, iN1, iN2, iN3, iN4, iN5, iN6, iN7, iN8     ; Solid  Element")
    # Generate 3D SOLID elements for Main Concrete Cube
    script.append("; SOLID elements for Main Concrete Cube")
    elem_id = 0
    for k in range(div_z):
        for j in range(div_y):
            for i in range(div_x):
                elem_id += 1

                n1 = 1 + i + j * nodes_x + k * (nodes_x * nodes_y)
                n2 = n1 + 1
                n3 = n1 + nodes_x + 1
                n4 = n1 + nodes_x
                
                n5 = n1 + (nodes_x * nodes_y)
                n6 = n5 + 1
                n7 = n5 + nodes_x + 1
                n8 = n5 + nodes_x
                
                script.append(f"{elem_id}, SOLID, 1, 0, {n1}, {n2}, {n3}, {n4}, {n5}, {n6}, {n7}, {n8}")

    # Helper function to generate 3D SOLID elements using grid-based lookup
    def generate_solid_elements(nodes_dict, x_grid, y_grid, z_layers, mat_id, start_elem_id, script):
        """
        Generate 8-node hexahedral SOLID elements from a grid of nodes.
        Args:
            nodes_dict: Dictionary mapping node_id -> (x, y, z)
            x_grid: List of X coordinates for the grid
            y_grid: List of Y coordinates for the grid
            z_layers: List of Z coordinates (bottom to top)
            mat_id: Material ID for elements
            start_elem_id: Starting element ID
            script: Script list to append element definitions
        Returns:
            Next element ID after all elements generated
        """
        # Build coordinate-to-node-id lookup (rounded to 3 decimals for float matching)
        coord_to_id = {}
        for nid, (x, y, z) in nodes_dict.items():
            coord_to_id[(round(x, 3), round(y, 3), round(z, 3))] = nid
        
        elem_id = start_elem_id
        # Iterate through all Z layers (bottom to top)
        for k in range(len(z_layers) - 1):
            z_bot, z_top = round(z_layers[k], 3), round(z_layers[k + 1], 3)
            # Iterate through grid cells in XY plane
            for row in range(len(y_grid) - 1):
                for col in range(len(x_grid) - 1):
                    x0, x1 = round(x_grid[col], 3), round(x_grid[col + 1], 3)
                    y0, y1 = round(y_grid[row], 3), round(y_grid[row + 1], 3)
                    
                    # Bottom face (CCW: BL, BR, TR, TL)
                    n1 = coord_to_id[(x0, y0, z_bot)]
                    n2 = coord_to_id[(x1, y0, z_bot)]
                    n3 = coord_to_id[(x1, y1, z_bot)]
                    n4 = coord_to_id[(x0, y1, z_bot)]
                    
                    # Top face (CCW: BL, BR, TR, TL, vertically aligned)
                    n5 = coord_to_id[(x0, y0, z_top)]
                    n6 = coord_to_id[(x1, y0, z_top)]
                    n7 = coord_to_id[(x1, y1, z_top)]
                    n8 = coord_to_id[(x0, y1, z_top)]
                    
                    elem_id += 1
                    script.append(f"{elem_id}, SOLID, {mat_id}, 0, {n1}, {n2}, {n3}, {n4}, {n5}, {n6}, {n7}, {n8}")
        return elem_id

    # # Generate 3D SOLID elements for Lean Concrete
    # script.append("; SOLID elements for Lean Concrete (8-node hexahedra)")
    # lean_x_grid = [-lean_ext] + [i * dx for i in range(nodes_x)] + [L_x + lean_ext]
    # lean_y_grid = [-lean_ext] + [j * dy for j in range(nodes_y)] + [L_y + lean_ext]
    # lean_z_layers = [-lean_ext, 0.000]  # Bottom to top
    # elem_id = generate_solid_elements(lean_concrete_nodes, lean_x_grid, lean_y_grid, lean_z_layers, 2, elem_id, script)
    # max_Lean_elem_ID = elem_id
    
    # When lean concrete is disabled, set these to concrete max values
    max_Lean_Node_ID = concrete_node_max
    max_Lean_elem_ID = elem_id

    # Generate 3D SOLID elements for Soil
    script.append("; SOLID elements for Soil (8-node hexahedra)")
    # Build soil grid lines to exactly match node generation coordinates
    # X grid: must match the j loop in node generation
    soil_x_grid = []
    for j in range(2*div_xs + nodes_x + 2*nb_lean_grids):
        if j < div_xs:
            x = -Lscx - lean_thk + j * dxs
        elif j < div_xs + nodes_x + 2*nb_lean_grids:
            inner_j = j - div_xs
            if inner_j == 0:
                x = -lean_thk
            elif inner_j == nodes_x + nb_lean_grids:
                x = L_x + lean_thk
            else:
                x = (inner_j - nb_lean_grids) * dx
        else:
            x = L_x + lean_thk + (j - div_xs - nodes_x - 2*nb_lean_grids + 1) * dxs
        soil_x_grid.append(round(x, 3))
    
    # Y grid: must match the i loop in node generation
    soil_y_grid = []
    for i in range(2*div_ys + nodes_y + 2*nb_lean_grids):
        if i < div_ys:
            y = -Lscy - lean_thk + i * dys
        elif i < div_ys + nodes_y + 2*nb_lean_grids:
            inner_i = i - div_ys
            if inner_i == 0:
                y = -lean_thk
            elif inner_i == nodes_y + nb_lean_grids:
                y = L_y + lean_thk
            else:
                y = (inner_i - nb_lean_grids) * dy
        else:
            y = L_y + lean_thk + (i - div_ys - nodes_y - 2*nb_lean_grids + 1) * dys
        soil_y_grid.append(round(y, 3))
    
    soil_z_layers = [round(z0 + k * dzs, 3) for k in range(nodes_zs)]  # Bottom to top
    elem_id = generate_solid_elements(Soil_nodes, soil_x_grid, soil_y_grid, soil_z_layers, 3, elem_id, script)
    max_Soil_elem_ID = elem_id

    # max_elem_ID = elem_id
    script.append(" ")    
    script.append(" ")
    script.append("*GROUP")
    script.append("; NAME, NODE_LIST, ELEM_LIST, PLANE_TYPE")
    max_node_list=nodes_x * nodes_y * nodes_z
    max_node_elem=div_x * div_y * div_z
    script.append(f" RAC, 1to{max_node_list}, 1to{max_node_elem},0")
    script.append(f" LEAN, {max_node_list+1}to{max_Lean_Node_ID}, {max_node_elem+1}to{max_Lean_elem_ID},0")
    script.append(f" SOIL, {max_Lean_Node_ID+1}to{max_Soil_Node_ID}, {max_Lean_elem_ID+1}to{max_Soil_elem_ID},0")    
    script.append(" ")   
    script.append("*BNDR-GROUP  ; Boundary Group")
    script.append("; NAME, AUTOTYPE")
    script.append(" CS1, 0")
    #script.append(" LEAN, 1")
 
    script.append(" ")   
    script.append("*LOAD-GROUP")    
    script.append(" self")
    
    script.append(" ")
    script.append("*MATERIAL")
    script.append("; iMAT, TYPE, MNAME, SPHEAT, HEATCO, PLAST, TUNIT, bMASS, DAMPRATIO, [DATA1]           ; STEEL, CONC, USER")
    script.append(" 1, CONC , RAC25-B30         , 0.277, 1.19, , C, NO, 0.05, 2,  3.8300e+09,  0.18,  1.0000e-05,  2329,     0")
    script.append(" 2, CONC , LeanConcrete      , 0.250, 2.30, , C, NO, 0.05, 2,  1.6000e+09,  0.18,  1.0000e-05,    2200,     0")
    script.append(" 3, USER , Soil              , 0.30, 1.7, , C, NO, 0, 2,  1.0000e+08,  0.18,  1.0000e-05,    1800,     0")
    script.append(" 4, USER , Foam              , 0.31, 0.03, , C, NO, 0, 2,  1.0000e+07,  0.18,  1.0000e-05,    100,     0")    
    script.append(" ")
    script.append("*MATL-COLOR")
    script.append("; iMAT, W_R, W_G, W_B, HF_R, HF_G, HF_B, HE_R, HE_G, HE_B, bBLEND, FACT")
    script.append(" 1, 255,   0,   0,    0, 255,   0,    0,   0, 255,  NO, 0.5")
    script.append(" 2, 255,   0,   0,    0, 255,   0,    0,   0, 255,  NO, 0.5")
    script.append(" 3, 255,   0,   0,    0, 255,   0,    0,   0, 255,  NO, 0.5")
    script.append(" 4, 255,   0,   0,    0, 255,   0,    0,   0, 255,  NO, 0.5")
    
    script.append(" ")
    script.append("*TDM-TYPE    ; Time Dependent Material")
    script.append("; NAME=NAME, CODE, STR, HU, VOL, AGE, CFACTA, CFACTB, TYPE, [ACI1 or ACI2]     ; CODE=ACI")
    script.append(" NAME=Creep_RAC50, ACI, 2.59e+06, 70, 0.26, 3, 4, 0.85, CODE, MOIST, 0.12, 33.3, 4, 347") 

    script.append(" ")
    script.append("*TDM-ELAST   ; Time Dependent Material(Comp. Strength)")
    script.append("; NAME=NAME, TYPE, CODE, STRENGTH, A, B                          ; TYPE=CODE(Korean Standard, ACI)")
    script.append(" NAME=CS_RAC50, CODE, ACI, 2.59e+06, 13.9, 0.86") 

    script.append(" ")
    script.append("*TDM-LINK    ; Time Dependent Material Link")
    script.append("; iMAT, TDM-TYPE1(CREEP/SHRINKAGE), TDM-TYPE2(ELASTICITY)")
    script.append(" 1, Creep_RAC50, CS_RAC50") 

    script.append(" ")
    script.append("*STLDCASE    ; Static Load Cases")
    script.append("; LCNAME, LCTYPE, DESC")
    script.append(" self , CS, ") 
    
    script.append(" ")
    script.append("*CONSTRAINT    ; Supports")
    script.append("; NODE_LIST, CONST(Dx,Dy,Dz,Rx,Ry,Rz), GROUP")
    max_node_list1=nodes_x * nodes_y
    ## For Only Concrete Cube
    script.append(f" 1to{max_node_list1}, 111000, CS1")     # Need to be considered for changing
     
    ## For Concrete Cube + Lean Concrete
    # script.append(f" {bt_lot1}to{bt_lot2}, 111000, CS1")    
    ##script.append(f" {max_node_list1+1}to{max_Lean_Node_ID}, 111000, CS1")    

    ## For Concrete Cube + Lean Concrete + Soil
    script.append(f" {Soil_nodes1}to{Soil_nodes2}, 111000, CS1")    # Need to be considered for adding more supports (4 sides)

    script.append(" ")
    script.append("*USE-STLD, self")
    
    script.append(" ")
    script.append("*SELFWEIGHT    ; Self Weight")     
    script.append("; X, Y, Z, GROUP")         
    script.append("0, 0, -1, self")         
    script.append("; End of data for load case [self] -------------------------")  
    
    script.append(" ")
    script.append(" ")
    script.append("*HYD-PRTEMPER    ; Prescribed Temperature ")        
    script.append("; NODE_LIST, TEMPERATURE, GROUP ")
    ## For Only Concrete Cube    
    #script.append(f" 1to{max_node_list1}, 26, CS1")
    ## For Concrete Cube + Lean Concrete
    #script.append(f" {bt_lot1}to{bt_lot2}, 26, CS1")    
    script.append(f" {Soil_nodes1}to{Soil_nodes2}, 26, CS1")    

    script.append(" ")
    script.append("*HYD-HEATSRCF    ; Heat Source Function ")
    script.append("; FUNC=NAME, TYPE, SCALE, bTEMPER            ; TYPE=USER (line1) ")
    script.append(";      TIME1, VALUE1, TIME2, VALUE2, ...     ;           (from line 2) ")
    script.append("; [VALUE] K, ALPHA or CTYPE, TEMPER, CONTENT ")
    script.append(" FUNC=HS_RAC50, USER, 1, YES")  

    n_hours=170
    Alpha=60.98-32
    b=0.1134
    c=5.966

    for i in range(n_hours*2+1):
        time = i*0.5
        temp = Alpha * (1 - math.exp(-b * (time - c)))
        if temp < 0:
            temp = 0.0
        script.append(f"          {time:.4f},   {temp:.3f}")

    script.append(" ")
    script.append("*HYD-CONVCOEF    ; Convection Coefficient Function ")
    script.append("; FUNC=NAME, TYPE, COEFFICIENT             ; TYPE=CONST ")
    script.append("; FUNC=NAME, TYPE, SCALE                   ; TYPE=USER (line 1) ")
    script.append(";      TIME1, VALUE1, TIME2, VALUE2, ...   ;           (from line 2)")
    script.append("   FUNC=Func_Base, CONST, 14 ")
 
    script.append(" ")
    script.append("*HYD-AMBTEMPF    ; Ambient Temperature Function ")
    script.append("; FUNC=NAME, TYPE, TEMPER                    ; TYPE=CONST ")         
    script.append("; FUNC=NAME, TYPE, MAXT, MEANT, DELAY        ; TYPE=SINE ")
    script.append("; FUNC=NAME, TYPE, SCALE                     ; TYPE=USER (line 1) ")
    script.append(";      TIME1, VALUE1, TIME2, VALUE2, ...     ;           (from line 2) ")  
    script.append("   FUNC=Ambient_Lab, CONST, 26 ")

    script.append(" ")
    script.append("*HYD-HEATSRC    ; Assign Heat Source ")  
    script.append("; ELEM_LIST, FUNCNAME ")
    script.append(f"   1to{max_node_elem}, HS_RAC50")
    script.append(" ")  

    script.append(" ")
    script.append("*HYD-CONBNDR    ; Element Convection Boundary")
    script.append("; ELEM_LIST, CCFUNC, ATFUNC, FACE, GROUP ")         
    script.append(f"   {div_x*div_y*(div_z-1)+1}to{div_x*div_y*(div_z)}, Func_Base, Ambient_Lab, 2, CS1 ")
    for i in range(div_z):
        script.append(f"   {i*div_x*div_y+1}to{i*div_x*div_y+div_x}, Func_Base, Ambient_Lab, 3, CS1 ") 
    script.append(f"   1to{div_x*div_y*div_z-div_x+1}by{div_x}, Func_Base, Ambient_Lab, 6, CS1 ")
    for i in range(div_z):
        script.append(f"   {(i+1)*div_x*div_y-div_x+1}to{(i+1)*div_x*div_y}, Func_Base, Ambient_Lab, 5, CS1 ")    
    script.append(f"   {div_x}to{div_x*div_y*div_z}by{div_x}, Func_Base, Ambient_Lab, 4, CS1 ")
    script.append(f"   1to{div_x*div_y}, Func_Base, Ambient_Lab, 1, CS1 ")

    script.append(" ")      
    script.append("*HYD-STAGE    ; Define Construction Stage For Hydration ")        
    script.append("; NAME=NAME, BINI-TEMP, INI-TEMP              ; line 1")      
    script.append("; STEP=DAY1, DAY2, ...                        ; line 2 ")      
    script.append("; AELEM=GROUP1, GROUP2, ...                   ; line 3 ")        
    script.append("; ABNDR=BGROUP1, BGROUP2, ...                 ; line 4 ")    
    script.append("; DBNDR=BGROUP1, BGROUP2, ...                 ; line 5 ")      
    script.append("; ALOAD=LGROUP1, DAY1, LGROUP2, DAY2, ...     ; line 6 ")        
    script.append("; DLOAD=LGROUP1, DAY1, LGROUP2, DAY2, ...     ; line 7 ")    
    IniTemp=32
    n_hours1=170
    script.append(f"  NAME=CS1_casting, YES, {IniTemp} ")
    # Generate step list programmatically
    steps = ", ".join(str(i) for i in range(1, n_hours1 + 1))
    script.append(f"  STEP={steps} ")                
    script.append("  AELEM=RAC ")      
    script.append("  ABNDR=CS1 ")      
    script.append("  ALOAD=self, 3")        
    
    script.append(" ")    
    script.append("*HYD-CTRL    ; Hydration Analysis Control ")      
    script.append("; bLAST-FINAL, STAGE, CN-FACTOR, INIT-TEMPER, EVAL, bUSEEA, bINCSW, SWF, bCNS, TYPE, [CCM] ")        
    script.append("; [CCM] : 0, iITER, TOL or 1, PHI1, iT1, PHI2, iT2 ")        
    script.append("  YES, , 0.5, 32, GAUSS, YES, NO, -1, YES, BOTH, 0, 5, 0.001 ")      
    
    script.append(" ")        
    script.append("*HYD-NODE    ; Heat of Hydration Node ")     
    script.append("; NAME, iNODE, iCOMP, iType, iElem ")     
    Node_Tem_max_ID = math.ceil((nodes_x * nodes_y * nodes_z) / 2)
    script.append(f"  N{Node_Tem_max_ID}-Max, {Node_Tem_max_ID}, 3, 0 ")  
    
     
    script.append(" ")    
    script.append(" ")        
    script.append(" ")    
    script.append(" ")        
    script.append(" ")    
    
    
    
    
    
    
    
    
    script.append(" ")      
    script.append("*ENDDATA")                     
    return "\n".join(script)


def export_output(text: str, filename: str | None = None) -> str:
    """Write `text` to `filename`. If `filename` is None, save to
    'mct_script_output.txt' in the current working directory.   
    Returns the path to the written file.
    """
    if filename:
        out_path = Path(filename)
    else:
        out_path = Path(os.getcwd()) / "RCAscript_2layer.mct"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    return str(out_path)


def _main():
    parser = argparse.ArgumentParser(description="Generate MCT script and optionally export to a text file")
    parser.add_argument("-o", "--output", help="Path to output text file (optional). If omitted a default 'RCAscript_output.mct' will be created.")
    args = parser.parse_args()

    result = generateMct2()
    print(result)

    out_file = export_output(result, args.output)
    print(f"Saved output to: {out_file}")


if __name__ == "__main__":
    _main()