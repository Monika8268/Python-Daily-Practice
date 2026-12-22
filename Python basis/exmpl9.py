#Building user configuration

test_settings = {
    'theme':'Blue',
    'language':'English',
    'notification':'Enable'
}
def add_setting(setting, new_settings):
    key, value = new_settings 
    key = key.lower()
    value = value.lower()

    if key in setting:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."

    if key not in setting:
        setting[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"

add_setting({'theme': 'light', 'language': 'English'}, ('THEME', 'dark'))

print(add_setting)

def update_setting(setting, new_settings):
    key, value = new_settings 
    key = key.lower()
    value = value.lower()

    if key in setting:
        setting[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"

    if key not in setting:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(setting, key):

    key = key.lower()

    if key in setting:
        setting.pop(key)  
        return f"Setting '{key}' deleted successfully!"

    if key not in setting:
        return "Setting not found!" 

def view_settings(setting):

    if not setting:
        return f"No settings available." 
    else:
        result = "Current User Settings:\n"

        for key, value in setting.items():
            result += f"{key.capitalize()}: {value}\n"

        return result
    
print(add_setting(test_settings, ('VOLUME', 'HIGH')))
print(update_setting(test_settings, ('THEME', 'DARK')))
print(delete_setting(test_settings, 'LANGUAGE'))
print(view_settings(test_settings))
    