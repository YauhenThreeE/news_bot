import yaml
import os

# Function to load YAML configuration

def load_yaml_config() -> dict:
    """
    Load the YAML configuration file and return it as a dictionary.

    Returns:
        dict: Configuration settings.
    """
    config_path = os.path.join(os.path.dirname(__file__), 'config.yaml')
    with open(config_path, 'r') as file:
        config = yaml.safe_load(file)
    return config

# Testing is advised to ensure the function loads the configuration correctly. 