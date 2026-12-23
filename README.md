# SIFT and ORB keypoints

Detects keypoints in the same image with SIFT and with ORB and draws both results.

**More:** https://m-abdullah-ab.vercel.app/notebooks

![Saved output of the notebook](output.png)

## Run it

```sh
pip install -r requirements.txt jupyter
jupyter notebook SIFT_and_Orb_implementation.ipynb
```

Tests: `pip install pytest ipykernel nbclient`, then `pytest`. They run the notebook's code cells and check the results.

## Input image

`cat.jpeg` is `skimage.data.chelsea()` from [scikit-image](https://scikit-image.org/), a photo of a cat by Stefan van der Walt, released as CC0. It replaces the original input, which was not in the repo.

## Limits

- It finds 561 SIFT and 496 ORB keypoints. More keypoints does not mean better ones; that is not measured here.
- Tried on this one image only.
