.. _commandline:

Command Line Usage
==================

All functions in TMFC_denoise can be executed directly from the MATLAB command line or used in custom scripts without the GUI.

For non-interactive execution, including on HPC systems,
set ``options.headless = 1``.

Example scripts demonstrating typical command-line usage are available in the 
`examples <https://github.com/IHB-IBR-department/TMFC_denoise/tree/main/examples>`_ folder of the TMFC_denoise GitHub repository:

.. list-table::
   :class: tm-cli
   :header-rows: 1
   :widths: 53 47

   * - Script in ``examples/``
     - Purpose
   * - ``empirical_data/prepare_auditory_dataset.m``
     - Prepares the `auditory fMRI dataset <http://www.fil.ion.ucl.ac.uk/spm/data/auditory/>`_ from the SPM website.
   * - ``empirical_data/prepare_facerep_dataset.m``
     - Prepares the `face repetition fMRI dataset <http://www.fil.ion.ucl.ac.uk/spm/data/face_rep/>`_ from the SPM website.
   * - ``TMFC_denoise_Example_01_Auditory_dataset.m``
     - Example of TMFC_denoise usage (block design, auditory dataset).
   * - ``TMFC_denoise_Example_02_Facerep_dataset.m``
     - Example of TMFC_denoise usage (event-related design, face repetition dataset).

For first-time users, we recommend starting with one of the two
``TMFC_denoise_Example_*.m`` scripts listed in the last two rows
of the table. These scripts automatically call the corresponding
dataset preparation functions, so there is no need to run them
separately.

When running an example script, you will be prompted to select
a working directory where the dataset will be downloaded,
preprocessed, and analyzed. All generated files and analysis
results will be stored within this directory.

These scripts illustrate the full processing workflow, including dataset preparation, mask generation, denoising, and quality-control steps.  
They can be used as templates for adapting TMFC_denoise to other fMRI studies.

If you wish to prepare the datasets separately, the dataset
preparation functions accept a working directory as an optional
input argument::

    prepare_auditory_dataset(work_dir);
    prepare_facerep_dataset(work_dir);

If no directory is specified, a folder selection dialog is opened.