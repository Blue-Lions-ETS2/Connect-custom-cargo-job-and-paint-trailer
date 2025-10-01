import os

def directory(path):
    # Replace the specified strings in all .sui files in the provided directory
    replace_strings = [
        "trailer_definition: trailer_def.scs.box.single_3.dryvan",
        "trailer_definition: trailer_def.scs.box.single_3.reefer",
        "trailer_definition: trailer_def.scs.box.single_3.curtain",
        "trailer_definition: trailer_def.scs.box.double_3_2.curtain",
        "trailer_definition: trailer_def.scs.box.double_3_2.dryvan",
        "trailer_definition: trailer_def.scs.box.double_3_2.reefer",
        "trailer_definition: trailer_def.scs.fueltank.single_3.fueltank",
        "trailer_definition: trailer_def.scs.chemtank.single_3.paint"
    ]

    # Iterate over the .sui files in the directory
    for filename in os.listdir(path):
        if filename.endswith('.sui'):
            file_path = os.path.join(path, filename)
            with open(file_path, 'r') as file:
                lines = file.readlines()
            
            with open(file_path, 'w') as file:
                for line in lines:
                    if not any(replace_string in line for replace_string in replace_strings):
                        file.write(line)

# Example usage: - edited
script_dir = os.path.dirname(os.path.abspath(__file__))
mod_path = os.path.join(script_dir, 'MOD/ms2_content/def/vehicle/trailer') # Rewrite your folder path, if different
directory(mod_path)