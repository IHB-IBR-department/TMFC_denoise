<p align="center">
  <img src="illustrations/TMFC_denoise_logo.svg" width="450" alt="TMFC denoise">
</p>

![GitHub License](https://img.shields.io/github/license/Masharipov/TMFC_denoise)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.17176264.svg)](https://doi.org/10.5281/zenodo.17176264)

**TMFC denoise** is a MATLAB toolbox for SPM12/SPM25 that performs GLM-based denoising and quality control of task fMRI data in MNI and individual (native) space.

This toolbox allows you to **add noise regressors** to the original general linear model (GLM), calculate **framewise displacement (FD)**, Derivative of root mean square VARiance over voxelS **(DVARS)**, and **FD-DVARS correlation** before and after denoising. 

The updated GLMs can be used for **task-activation analysis**, **single-trial estimation**, and **task-modulated functional connectivity (TMFC) analysis**.

## Documentation

- [Online documentation](https://tmfc-denoise.readthedocs.io/)
- [PDF user manual](TMFC_denoise_manual.pdf)
- [Usage examples](examples)

For examples of how to use TMFC_denoise via the command line, please see the [examples folder](examples).

## Citation 
If you use **TMFC_denoise** in your research, please cite the following paper:

Masharipov, R., Ireddy, A., Didur, M., Cherednichenko, D., & Kireev, M. (2026). Denoising for task-modulated functional connectivity: Current practices, empirical benchmarking, and an SPM toolbox. Network Neuroscience, 1–35. https://doi.org/10.1162/netn.a.605

## Installation
TMFC_denoise is available as a separate toolbox and as part of the **TMFC toolbox** (https://github.com/IHB-IBR-department/TMFC_toolbox).

1) Add SPM12/SPM25 to your MATLAB path.
2) Add **TMFC_denoise** <ins>OR</ins> **TMFC_toolbox** to your MATLAB path (Home --> Set Path --> Add with Subfolders --> Select TMFC_denoise <ins>OR</ins> TMFC_toolbox folder).
3) Enter **TMFC_denoise** in the command window to open the TMFC_denoise GUI <br/>
   or <br/>
   Enter **TMFC** in the command window to open the TMFC toolbox GUI, then press **Tools --> Denoise** button.

TMFC_denoise can be run via GUI or the command line. To run TMFC_denoise via the command line, see [*TMFC_denoise.m*](TMFC_denoise.m) function.


## Important: Input GLM Requirements

**Before running TMFC_denoise**, make sure that:

1. Your first-level GLMs have been **specified and estimated in SPM12/SPM25**.
2. Each GLM includes the **six head motion (realignment) parameters** as nuisance regressors for every session.

In SPM, these parameters are typically added during first-level model specification via **Multiple regressors**, using the corresponding `rp_*.txt` files.

**Important:** Simply having `rp_*.txt` files in your dataset is not sufficient. The six motion regressors must be included in the original `SPM.mat` model (`SPM.Sess.C`). Equivalent motion-parameter files can also be used.

For details, see the [documentation](https://tmfc-denoise.readthedocs.io).


## Options

<img src = "illustrations/TMFC_denoise_options.PNG" width = 500>


## Results

<img src = "illustrations/TMFC_denoise_results.PNG" width = 700>

## Functionality of the TMFC_denoise toolbox:

- (1) Calculates head motion parameters (temporal derivatives and quadratic
     terms) (**6HMP, 12HMP, 24HMP**). Temporal derivatives are computed as backward differences
     (Van Dijk et al., 2012). Quadratic terms represent 6 squared motion
     parameters and 6 squared temporal derivatives (Satterthwaite et al., 2012).

- (2) Calculates **framewise displacement (FD)** as the sum of the absolute values
     of the derivatives of translational and rotational motion parameters
     (Power et al., 2012). Also computes **task-FD correlations**.

- (3) Creates spike regressors based on a user-defined FD threshold (**Spike Regression**). For each
     flagged time point, a unit impulse function is included in the general linear
     model; it has the value 1 at that time point and 0 elsewhere
     (Lemieux et al., 2007; Satterthwaite et al., 2012).
  
- (4) Creates **eroded WM and CSF masks**.

- (5) Creates **aCompCor** regressors (Behzadi et al., 2007). Calculates either a fixed
     number of principal components (PCs) or a variable number of PCs
     that explain 50% of the signal variability separately for the eroded WM
     and CSF masks (Muschelli et al., 2014).   
 
- (6) Creates **WM/CSF regressors** (Fox et al., 2005). Calculates the average
     BOLD signal separately for eroded WM and CSF masks. Optionally
     calculates derivatives and quadratic terms (Parkes et al., 2017) (**2PHYS, 4PHYS, 8PHYS**).

- (7) Creates global signal regressor (Fox et al., 2005, 2009). Calculates the average
     BOLD signal for the whole-brain mask. Optionally calculates
     derivatives and quadratic terms (Parkes et al., 2017) (**GSR, 2GSR, 4GSR**).

- (8) Calculates **DVARS** (Derivative of root mean square VARiance over voxelS), defined as the
     RMS of the differentiated BOLD time series within the GM mask (Muschelli et al., 2014).
     Also computes **FD-DVARS correlations** and **task-DVARS correlations**. 
     DVARS is computed both before and after noise regression 
     (for the original and updated GLM, respectively).

- (9) Adds noise regressors to the original model and estimates the updated model. The noise
     regressors and the updated model are stored in the TMFC_denoise subfolder.

- (10) Optionally applies robust weighted least squares (**rWLS**) for model estimation (Diedrichsen & Shadmehr, 2005).
     It assumes that each image has its own variance parameter; some scans
     may be disrupted by noise (high variance). In the first pass, SPM 
     estimates the noise variances; in the second pass, each image
     is reweighted by the inverse of its variance.

- (11) Creates quality control (QC) plots, including subject-level FD-DVARS plots,
     group-level FD-DVARS summaries, motion summaries, and task-correlation summaries.

- (12) Creates TMFC_denoise reports containing denoising parameters,
     mask-generation settings, motion statistics, task-motion correlations,
     FD-DVARS metrics, and nuisance-regressor summaries. Reports can be used
     to facilitate reporting of denoising procedures in scientific manuscripts.

- (13) Supports denoising in **individual (native) space**. Tissue masks are generated in the spatial geometry of each subject's functional images. Existing SPM deformation fields can be reused.

- (14) Supports **parallel computations** with configurable numbers of workers and memory limits.

**Note**: 
**Beta scrubbing** for beta-series correlation (BSC) analyses is available through the TMFC toolbox. During beta-series estimation, trials associated with excessive head motion can be excluded using a user-defined FD threshold.

## Usage examples

Two command-line examples are provided:

- [Example 1: Auditory dataset (block design)](examples/TMFC_denoise_Example_01_Auditory_dataset.m)
- [Example 2: Face repetition dataset (event-related design)](examples/TMFC_denoise_Example_02_Facerep_dataset.m)

Both examples automatically download the corresponding dataset from the SPM website, perform spatial preprocessing, specify and estimate the original GLM, and run TMFC_denoise.

Users can select a working directory outside the toolbox installation folder. Previously downloaded data and completed preprocessing steps are reused when available.
