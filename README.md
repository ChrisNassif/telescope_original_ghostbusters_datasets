# Original Ghostbuster Data

This repository contains the data for the paper "Ghostbuster: Detecting Text Ghostwritten by Large Language Models" <a href="https://arxiv.org/abs/2305.15047">(arxiv)</a>.


## Note for Telescope's Additions and Modifications

This is the ghostbusters datasets with the original dataset formatting. For the Telescope paper, we do not use these datasets themselves in the experiments, but instead convert them into an easier and more standardized format. These datasets are still useful since they contain the original prompts used to generate them, so we still use them to generate new datasets based off of them. Once we have generated the datasets, we then can convert them into the standardized format that the rest of the datasets are in. The standardized format is simply a csv that contains 2 columns, the "text" (which is a string) and whether or not the text is "generated" (which is a boolean).

This repository also additionally contains the GPT4o and Deepseek generated datasets that the Telescope paper contributes in the original ghostbusters formatting. If you would like to access the GPT4o and Deepseek generated datasets in the standardized formatting, please see the telescope_datasets repository on huggingface: https://huggingface.co/datasets/Aanimated/telescope_datasets. 