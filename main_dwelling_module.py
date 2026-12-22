import bpy  # type: ignore

from main_dwelling import config as dwelling_config
from main_dwelling.build_context import get_main_dwelling_dimensions
from main_dwelling.build_pipeline import run_main_dwelling_build_pipeline
from main_dwelling.deck import build_north_deck
from main_dwelling.materials_nodes import (
    create_textured_material,
)
from main_dwelling.porch import build_porch_south_side, build_simple_open_porch, build_verandah_west_side
from main_dwelling.runtime_context import get_main_dwelling_runtime_context
from main_dwelling.structure import (
    _create_exterior_walls,
    _create_floors,_create_floors2, _create_floors3, _create_floors4, _create_floors5,
    _create_180_degree_staircase_southwest,
    _create_180_degree_staircase_southmiddle,
    _create_staircase_southmiddle2,
    _create_staircase_southmiddle3,
    _create_staircase_southmiddle4,
)
from materials import get_floor_wood_material

# === MAIN BUILDING FUNCTIONS ===

def build_main_dwelling_simple_porch(origin=(0, 0, 0), show_roof=True, roof_style="traditional", option=1):
    """
    Build the main dwelling with a SIMPLE OPEN PORCH entrance option:
    - 2.5m × 1.5m deck (same width as enclosed porch, but only 1.5m deep)
    - No walls - just a roof and deck
    - Monopitch (single-slope) roof sloping outward from building
    - Main entrance door on the main structure's west wall (not on porch)

    Args:
        origin: (x, y, z) tuple for building location
        show_roof: Boolean to show/hide main roof for interior viewing
        roof_style: supported styles include "traditional", "flush", and "gable_150mm"
    """
    ox, oy, oz = origin
    
    # Dimensions from specifications
    (
        WIDTH,
        ENCLOSED_WIDTH,
        NORTH_RECESS,
        LENGTH,
        GROUND_FLOOR_HEIGHT,
        FIRST_FLOOR_HEIGHT,
        TOTAL_HEIGHT,
        EXTERIOR_WALL_THICKNESS,
        INTERIOR_WALL_THICKNESS,
        ROOF_PITCH,
        ROOF_OVERHANG,
    ) = get_main_dwelling_dimensions()

    runtime_context = get_main_dwelling_runtime_context()
    ground_floor_north_recess_dining_only = dwelling_config.GROUND_FLOOR_NORTH_RECESS_DINING_ONLY
    ground_floor_north_guest_bedroom_width = dwelling_config.GROUND_FLOOR_NORTH_GUEST_BEDROOM_WIDTH
    
    # Materials
    potius_mat = create_textured_material(
        "PotiusExterior",
        runtime_context.exterior_texture_path,
    )
    floor_mat = get_floor_wood_material()
    
    # === CREATE SHARED COMPONENTS ===
    _create_exterior_walls(
        ox,
        oy,
        oz,
        WIDTH,
        ENCLOSED_WIDTH,
        LENGTH,
        GROUND_FLOOR_HEIGHT,
        FIRST_FLOOR_HEIGHT,
        EXTERIOR_WALL_THICKNESS,
        NORTH_RECESS,
        potius_mat,
        option=option,
        ground_floor_north_recess_dining_only=ground_floor_north_recess_dining_only,
        ground_floor_north_guest_bedroom_width=ground_floor_north_guest_bedroom_width,
    )
    if option == 1:
        _create_floors(ox, oy, oz, WIDTH, LENGTH, GROUND_FLOOR_HEIGHT, EXTERIOR_WALL_THICKNESS, floor_mat)
        _create_180_degree_staircase_southwest( ox, oy, oz, WIDTH, LENGTH, GROUND_FLOOR_HEIGHT, EXTERIOR_WALL_THICKNESS, floor_mat, )
        # === SIMPLE OPEN ENTRANCE PORCH (WEST SIDE) ===
        build_simple_open_porch( ox, oy, oz, LENGTH, GROUND_FLOOR_HEIGHT, EXTERIOR_WALL_THICKNESS, floor_mat, create_textured_material, runtime_context.porch_deck_texture_path,)

    if option == 2:
        _create_floors2(ox, oy, oz, WIDTH, LENGTH, GROUND_FLOOR_HEIGHT, EXTERIOR_WALL_THICKNESS, floor_mat)
        _create_staircase_southmiddle2( ox+0.2, oy-2.95, oz+0.1, floor_mat, )

    if option == 3:
        _create_floors3(ox, oy, oz, WIDTH, LENGTH, GROUND_FLOOR_HEIGHT, EXTERIOR_WALL_THICKNESS, floor_mat)
        _create_staircase_southmiddle3( ox+0.2, oy-2.95, oz+0.1, floor_mat, )

    if option == 4:
        _create_floors4(ox, oy, oz, WIDTH, LENGTH, GROUND_FLOOR_HEIGHT, EXTERIOR_WALL_THICKNESS, floor_mat)
        _create_staircase_southmiddle4( ox+2.06, oy-2.24, oz+0.1, floor_mat, )
        build_porch_south_side( ox, oy, oz, WIDTH, LENGTH,
            GROUND_FLOOR_HEIGHT,
            EXTERIOR_WALL_THICKNESS,
            floor_mat,
            create_textured_material,
            runtime_context.porch_deck_texture_path,
            potius_mat,
            west_corner_miter_run=1.80,
        )
        build_verandah_west_side( ox, oy, oz, WIDTH, LENGTH,
            floor_mat,
            create_textured_material,
            runtime_context.porch_deck_texture_path,
            south_overlap=0.0,south_corner_miter_run=1.80,
        )

    if option == 5:
        _create_floors5(ox, oy, oz, WIDTH, LENGTH, GROUND_FLOOR_HEIGHT, EXTERIOR_WALL_THICKNESS, floor_mat)
        _create_staircase_southmiddle4( ox+2.06, oy-2.24, oz+0.1, floor_mat)
        build_porch_south_side( ox, oy, oz, WIDTH, LENGTH,
            GROUND_FLOOR_HEIGHT,
            EXTERIOR_WALL_THICKNESS,
            floor_mat,
            create_textured_material,
            runtime_context.porch_deck_texture_path,
            potius_mat,
            west_corner_miter_run=1.80,
        )
        build_verandah_west_side( ox, oy, oz, WIDTH, LENGTH,
            floor_mat,
            create_textured_material,
            runtime_context.porch_deck_texture_path,
            south_overlap=0.0,south_corner_miter_run=1.80,
        )

    
    run_main_dwelling_build_pipeline( ox, oy, oz, WIDTH, ENCLOSED_WIDTH, LENGTH, GROUND_FLOOR_HEIGHT, FIRST_FLOOR_HEIGHT,
        TOTAL_HEIGHT, EXTERIOR_WALL_THICKNESS, INTERIOR_WALL_THICKNESS, NORTH_RECESS, ROOF_PITCH, ROOF_OVERHANG,
        show_roof, roof_style, potius_mat, option=option,
        ground_floor_north_recess_dining_only=ground_floor_north_recess_dining_only,
        ground_floor_north_guest_bedroom_width=ground_floor_north_guest_bedroom_width,
    )   
    
    print(f"Main Dwelling with simple open porch built at origin {origin}") 
