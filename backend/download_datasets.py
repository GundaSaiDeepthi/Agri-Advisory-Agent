from datasets import load_dataset

# Download PlantVillage dataset into backend/data/
dataset = load_dataset("plantvillage", cache_dir="data/")

print(dataset)
print("Dataset downloaded successfully and cached inside backend/data/")
