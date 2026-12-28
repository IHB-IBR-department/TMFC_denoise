.. _select-anat:

Select Structural Images
========================

If the user chooses to calculate tissue-based regressors and/or DVARS, the ``TMFC_denoise`` GUI 
prompts them to select T1-weighted structural images in native space.

Structural images must be in native space, regardless of whether
denoising is performed in MNI or individual space.

For denoising in individual space, structural and functional images
must be spatially aligned before running TMFC_denoise.

After selecting structural images, the user can choose whether to
reuse existing SPM segmentation outputs or perform segmentation:

- :menuselection:`Use existing if available` (*default*).
- :menuselection:`Segment T1 images`.

When reuse is selected, TMFC_denoise searches the structural-image
folders for existing GM, WM, and CSF tissue-probability maps and
the required deformation fields.

Subjects for whom suitable segmentation outputs are not available
are segmented automatically.

For further details, see :ref:`masks`. 

.. raw:: latex

   \Needspace{30\baselineskip}

.. figure:: _static/select_anat.svg
   :align: center
   :width: 90%

   Select structural images GUI.

By default, the selector looks for subject folders under the same parent
folder as the first-level GLMs. If the T1 images are elsewhere, change
the parent folder in the selector. Select the ``ANAT`` subfolder for the
first subject and apply a filter (e.g., ``*T1*.nii``) that identifies one
native-space T1 image per subject. Supported formats include
``*.img``/``*.hdr``, ``*.nii`` and ``*.nii.gz``.

For a shared folder without subject subfolders, select it as the parent
folder and leave the ``ANAT`` subfolder as :menuselection:`Not selected`.
The filenames must identify the subjects.

Alternatively, all structural images can be selected manually — for example, when they are stored in a single folder. 
To do this, press: :menuselection:`Select all structural files manually` 

To open *Select structural images* GUI independently of the main ``TMFC_denoise`` function, run::
    
    anat_paths = tmfc_select_anat_GUI(subject_paths);

*Output:*

- ``anat_paths`` — Full paths to native-space T1-weighted structural images (cell array)  

.. raw:: latex

   \Needspace{25\baselineskip}

---------------------------------------------------------------------------

Example 1 — SPM-like Folder Structure
-------------------------------------

In this case, there is no need to change the parent folder to select structural images.

.. raw:: latex

   \begingroup\fvset{fontsize=\small,baselinestretch=0.88}

.. code-block:: text

   project/
   ├─ rawdata/      # DICOM
   └─ derivatives/  <-------- [Parent folder with ANAT subfolders (BY DEFAULT)]
      ├─ sub-01/    <-------------------------------- [Selected subject folder]
      │  ├─ anat/   <-------- [Select the ANAT subfolder for the first subject] (1)
      │  │  ├─ *T1*.nii  <--------------------------------- [Apply text filter] (2)
      │  │  └─ *T1*.nii derivatives (tissue seg., bias-corrected T1, etc.)
      │  ├─ func/
      │  │  ├─ run-01/
      │  │  │  ├─ Unprocessed functional files (*.nii)
      │  │  │  └─ Preprocessed functional files:
      │  │  │       • smoothed + normalized + realigned (e.g., swar*.nii)
      │  │  │       • unsmoothed + normalized + realigned (e.g., war*.nii)
      │  │  └─ run-02/ ...
      │  └─ stat/       # First-level models (one folder per GLM)
      │     ├─ GLM-01/
      │     │  ├─ SPM.mat    <------------------------- [Selected SPM.mat file]
      │     │  └─ TMFC_denoise/  <----------------------------- [Output folder]
      │     └─ GLM-02/ ...
      └─ sub-02/ ...

.. raw:: latex

   \endgroup

.. raw:: latex

   \Needspace{29\baselineskip}

---------------------------------------------------------------------------

Example 2 — BIDS-like Folder Structure
--------------------------------------

1. Change the parent folder from ``project/derivatives/firstlevel-spm`` to ``project``.
2. For the first subject, select ``ses-01/anat``.
3. Apply a text filter (e.g., ``*T1*.nii``) to select one T1 image per subject.

.. raw:: latex

   \begingroup\fvset{fontsize=\small,baselinestretch=0.88}

.. code-block:: text

   project/   <------------- [Select parent folder (contains sub-*/ses-*/anat)]  (1)
   ├── sub-01/
   │   ├── ses-01/
   │   │   ├── anat/   <----- [Select the ANAT subfolder for the first subject]  (2)
   │   │   │   └── *T1*.nii   <---------------------------- [Apply text filter]  (3)
   │   │   └── func/         # Unprocessed functional files
   │   └── ses-02/ ...
   ├── sub-02/ ...
   └── derivatives/
       ├── fmriprep/
       │   ├── sub-01/
       │   │   ├── ses-01/
       │   │   │   └── func/
       │   │   │       └── Preprocessed functional files:
       │   │   │           • smoothed + normalized + realigned
       │   │   │           • unsmoothed + normalized + realigned
       │   │   └── ses-02/ ...
       │   └── sub-02/ ...
       └── firstlevel-spm/  <-- [Default GLM parent folder] (Needs to be changed!)
           ├── sub-01/   <--------------------------- [Selected subject folder]
           │   ├── GLM-01/
           │   │   ├── SPM.mat   <--------------------- [Selected SPM.mat file]
           │   │   └── TMFC_denoise/  <------------------------ [Output folder]
           │   └── GLM-02/ ...
           └── sub-02/ ...

.. raw:: latex

   \endgroup

.. raw:: latex

   \Needspace{28\baselineskip}

---------------------------------------------------------------------------

Example 3 — Other (Non-BIDS) Folder Structure
---------------------------------------------

1. Change the parent folder from ``project/firstlevel-spm`` to ``project/nifti``.
2. For the first subject, select ``anat``.
3. Apply a text filter (e.g., ``*T1*.nii``) to select one T1 image per subject.

.. raw:: latex

   \begingroup\fvset{fontsize=\small,baselinestretch=0.88}

.. code-block:: text

   project/
   ├─ rawdata/   # DICOM
   ├─ nifti/   <------------------- [Select parent folder (contains sub-*/anat)]  (1)
   │  ├─ sub-01/
   │  │  ├─ anat/  <---------- [Select the ANAT subfolder for the first subject]  (2)
   │  │  │  ├─ *T1*.nii  <---------------------------------- [Apply text filter]  (3)
   │  │  │  └─ *T1*.nii derivatives (tissue seg., bias-corrected T1, etc.)
   │  │  └─ func/
   │  │     ├─ sess-01/
   │  │     │  ├─ Unprocessed functional files (*.nii)
   │  │     │  └─ Preprocessed functional files (*.nii):
   │  │     │     • smoothed + normalized + realigned
   │  │     │     • unsmoothed + normalized + realigned
   │  │     └─ sess-02/ ...
   │  └─ sub-02/ ...
   └─ firstlevel-spm/  <-- [Default GLM parent folder] (Needs to be changed!)
      ├─ sub-01/   <---------------------------------- [Selected subject folder]
      │  ├─ GLM-01/
      │  │  ├─ SPM.mat   <------------------------------ [Selected SPM.mat file]
      │  │  └─ TMFC_denoise/   <-------------------------------- [Output folder]
      │  └─ GLM-02/ ...
      └─ sub-02/ ...

.. raw:: latex

   \endgroup
