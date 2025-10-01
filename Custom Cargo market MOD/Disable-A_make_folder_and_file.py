import os

def directory(path):
    # Get all .sui files in the provided directory
    sui_files = [f for f in os.listdir(path) if f.endswith('.sui')]

    # Iterate over the .sui files
    for sui_file in sui_files:
        # Skip files ending with _cg.sui
        if sui_file.endswith('_cg.sui'):
            continue

        # Create a folder with the same name as the .sui file
        folder_name = os.path.splitext(sui_file)[0]
        folder_path = os.path.join(path, folder_name)
        os.makedirs(folder_path, exist_ok=True)

        # Create a file with the same name as the .sui file but with .sii extension
        file_name = os.path.join(folder_path, folder_name + '.sii')

        # Read the contents from body_data.txt
        body_data_path = os.path.join(path, 'body_data.txt')
        with open(body_data_path, 'r') as body_file:
            content = body_file.read()

        # Replace 'eleValue' with folder_name
        content = content.replace('eleValue', folder_name)

        # Replace 'twelValue' with folder_name prefixed with an underscore
        replacement_value = '_' + folder_name
        if len(replacement_value) == 13:
            replacement_value = replacement_value[:-1]
        content = content.replace('twelValue', replacement_value)

        # Replace 'twelValue' with folder_name prefixed with an underscore
        replacement_value = '_' + folder_name
        if len(replacement_value) == 13:
            # Additional code here
            pass

        # Write the modified content to the .sii file
        with open(file_name, 'w') as sii_file:
            sii_file.write(content)

# Example usage:
directory("C:/Users/zc/OneDrive/Desktop/New folder/ms2_content/def/cargo")
# directory("C:/Users/zc/OneDrive/Documents/Euro Truck Simulator 2/mod/ms2_content/def/cargo")