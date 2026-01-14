import folium
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import os
import xml.etree.ElementTree as ET
import argparse
import tempfile

def create_map_from_kml(kml_file, output_image='map.png'):
    """
    Generates a static map image from a KML file.
    """
    # 1. Parse the KML file
    tree = ET.parse(kml_file)
    root = tree.getroot()

    # Namespace dictionary to handle KML namespaces
    ns = {'kml': 'http://www.opengis.net/kml/2.2'}

    coordinates = []
    for placemark in root.findall('.//kml:Placemark', ns):
        coord_text = placemark.find('.//kml:Point/kml:coordinates', ns).text
        lon, lat, *_ = map(float, coord_text.strip().split(','))
        coordinates.append((lat, lon))

    if not coordinates:
        print("No coordinates found in the KML file.")
        return

    # 2. Create a map with folium
    m = folium.Map()

    # Add a PolyLine to connect all coordinates
    folium.PolyLine(locations=coordinates, color='blue').add_to(m)

    # Fit map to bounds
    m.fit_bounds(coordinates)

    # 3. Save the map as an HTML file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False) as tmp_file:
        m.save(tmp_file.name)
        output_html = tmp_file.name

    # 4. Use selenium to take a screenshot
    driver = None
    try:
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")

        driver = webdriver.Chrome(options=chrome_options)

        # Get the absolute path of the HTML file
        html_path = 'file://' + os.path.abspath(output_html)
        driver.get(html_path)

        # Wait for the map to render
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "leaflet-container")))

        driver.save_screenshot(output_image)
    finally:
        if driver:
            driver.quit()

        # Clean up the HTML file
        os.remove(output_html)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate a static map image from a KML file.')
    parser.add_argument('input_kml', help='The input KML file.')
    parser.add_argument('output_image', help='The output PNG image file.')
    args = parser.parse_args()
    create_map_from_kml(args.input_kml, output_image=args.output_image)
