from huggingface_hub import HfApi

api = HfApi()

api.upload_folder(
    folder_path="~/Projects/Telescope/ghostbusters_dataset_creation/ghostbuster-data",
    repo_id="Aanimated/telescope_original_ghostbusters_datasets",
    repo_type="dataset",
)
