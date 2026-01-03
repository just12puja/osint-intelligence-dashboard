import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def run_intelligence_pipeline():
    # Requirement: Manual terminal prompt for image path
    image_input = input("\nupload your image here : ").strip()
    image_path = image_input.replace('"', '').replace("'", "")
    
    if not os.path.exists(image_path):
        print(f"Error: File not found at {image_path}")
        return

    # --- BROWSER CONFIGURATION ---
    chrome_options = Options()
    chrome_options.add_argument("--headless=new") 
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    driver = webdriver.Chrome(options=chrome_options)
    wait = WebDriverWait(driver, 30)

    try:
        # --- PHASE 0: PI7 METADATA (TOTAL EXTRACTION) ---
        print("\n" + "="*60)
        print("PHASE 0: EXTRACTING ALL METADATA (PI7 TOOL)")
        print("="*60)
        
        driver.get("https://image.pi7.org/photo-metadata-viewer")
        
        upload_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
        upload_input.send_keys(os.path.abspath(image_path))
        
        # Wait for the processing to finish and fields to populate across all tabs
        time.sleep(8) 
        
        try:
            # Target the entire box identified as "metaeditorx"
            main_container = driver.find_element(By.ID, "metaeditorx")
            
            # Use a targeted selector to find all labels that contain metadata info
            # This covers the 'Commonly Used', 'Exif', 'Primary', and 'GPS' sections
            metadata_entries = main_container.find_elements(By.TAG_NAME, "label")
            
            found_any = False
            for entry in metadata_entries:
                try:
                    # Based on screenshots, tag name is in <span> or text, value is in <input>
                    # We check for the 'value' attribute of the input box
                    input_field = entry.find_element(By.TAG_NAME, "input")
                    tag_value = input_field.get_attribute("value").strip()
                    
                    # Try to get the tag name from the span first, then the input's 'name'
                    try:
                        tag_name = entry.find_element(By.TAG_NAME, "span").text.strip()
                    except:
                        tag_name = input_field.get_attribute("data-tag-name") or input_field.get_attribute("name")

                    # Print the output if a value exists
                    if tag_value and tag_name:
                        print(f"{tag_name}: {tag_value}")
                        found_any = True
                except:
                    continue
            
            if not found_any:
                print("Result: Meta data is not there.")
        except:
            print("Result: Meta data is not there.")

        # --- PHASE 1: AI IMAGE CHECKER ---
        print("\n" + "="*60)
        print("PHASE 1: VISUAL CONTENT ANALYSIS (AI IMAGE CHECKER)")
        print("="*60)
        
        driver.get("https://aiimagechecker.net/imagedetect")
        ai_upload = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
        ai_upload.send_keys(os.path.abspath(image_path))
        
        desc_box = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "div.whitespace-pre-wrap.font-mono")))
        print(desc_box.text)

        # --- PHASE 2: GEOSPY ---
        print("\n" + "="*60)
        print("PHASE 2: GEOSPATIAL INFERENCE (GEOSPY)")
        print("="*60)
        
        driver.get("https://aiimagechecker.net/geospy")
        geo_upload = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
        geo_upload.send_keys(os.path.abspath(image_path))
        
        loc_css = "div.bg-gray-50.rounded-lg.p-4.space-y-3"
        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, loc_css)))
        time.sleep(2)
        
        # Scrape the full text of the result container
        full_geo_output = driver.find_element(By.CSS_SELECTOR, "div.grid.grid-cols-1.md\\:grid-cols-2.gap-6").text
        print(full_geo_output)

    except Exception as e:
        print(f"\n[ERROR] Pipeline interrupted: {e}")
    finally:
        driver.quit()
        print("\n" + "="*60)
        print("ANALYSIS COMPLETE")
        print("="*60)

if __name__ == "__main__":
    run_intelligence_pipeline()