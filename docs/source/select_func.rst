.. _select-func:

Select Functional Images
========================

If the user chooses to calculate tissue-based regressors and/or DVARS,
the ``TMFC_denoise`` GUI prompts them to select preprocessed functional
images, preferably unsmoothed.

The selected images must correspond to the selected analysis space:

- **MNI space:** realigned and normalized functional images.
- **Individual (native) space:** realigned functional images
  coregistered to the structural T1-weighted image.

The selected functional images must match the spatial geometry,
number of scans, and temporal order of the images specified in
the original GLM.

.. note::

   The updated GLMs are specified and estimated using the functional images listed in the
   original ``SPM.mat`` files (the ``SPM.xY.VY`` field). Thus, if smoothed images were used originally,
   they will be retained in the updated GLMs, while tissue-based nuisance regressors will be calculated from the selected functional images.
   Although tissue-specific signals *can* be extracted from smoothed images (e.g., if unsmoothed data are unavailable),
   unsmoothed images are preferred for noise-regressor creation.

.. figure:: _static/select_func.svg
   :align: center
   :width: 90%

   Select functional images GUI.

By default, the selector uses the parent folder of the subject folders
selected for the first-level GLMs. Change it if the functional images
are stored under a different parent folder.

Select the ``FUNC`` subfolder for the first subject if needed, then apply
a text filter for the unsmoothed functional images. Examples include
``war*.nii`` or ``wr*.nii`` in MNI space and ``r*.nii`` or ``ar*.nii`` in
individual (native) space, depending on the preprocessing pipeline.

Images can be either ``*.img``/``*.hdr`` (3D) or ``*.nii`` (3D/4D). The ``*.nii.gz`` format is not supported.
Compressed functional NIfTI files (``*.nii.gz``) must be decompressed to ``*.nii`` before selection.

.. tip::

   If you leave the ``FUNC`` subfolder as :menuselection:`Not selected`,
   the toolbox tries to follow the relative paths in ``SPM.xY.VY``.
   You can apply the filter directly if the default parent folder and
   those paths are still correct.

Sessions/runs:

- For ``sub-01/func/run-*`` or ``sub-01/func/sess-*``, select ``func``.
- For ``sub-01/ses-*/func``, leave the subfolder unselected so that
  the toolbox can resolve each session separately.

For a shared folder without subject or run subfolders, select it as the
parent folder, leave the ``FUNC`` subfolder as :menuselection:`Not selected`
and apply the filter. In this layout, ``SPM.mat`` must reference 4D run
files. Select either one 4D file per run or one numbered 3D file per
scan (e.g., ``run-01_0001.nii``). Do not mix 3D and 4D files.

If the GLMs were **already specified for unsmoothed images**, simply press: :menuselection:`Preserve functional image paths from the SPM.mat files`

To open *Select functional images* GUI independently of the main
``TMFC_denoise`` function, run::

    func_paths = tmfc_select_func_GUI(SPM_paths,subject_paths);

For individual-space analysis, run::

    func_paths = tmfc_select_func_GUI(SPM_paths,subject_paths,'Native');

The optional third argument specifies the analysis space
(``'MNI'`` or ``'Native'``). If omitted, the GUI uses MNI space.

*Output:*

- ``func_paths``: structure array containing functional image paths
  for each subject.
- ``func_paths(iSub).fname``: cell array containing full paths and
  volume indices for all functional scans of subject ``iSub``,
  in the order corresponding to the original GLM.

.. raw:: latex

   \Needspace{25\baselineskip}

---------------------------------------------------------------------------

Example 1 — SPM-like Folder Structure
-------------------------------------

In this case, there is no need to change the parent folder to select functional images.

.. raw:: latex

   \begingroup\fvset{fontsize=\small,baselinestretch=0.88}

.. code-block:: text

   project/
   ├─ rawdata/      # DICOM
   └─ derivatives/  <------------------ [Parent folder with FUNC subfolders (BY DEFAULT)]
      ├─ sub-01/    <------------------------------------------ [Selected subject folder]
      │  ├─ anat/   
      │  │  ├─ *T1*.nii  
      │  │  └─ *T1*.nii derivatives 
      │  ├─ func/  <--------------- [Select the FUNC subfolder for the first subject] (1)
      │  │  ├─ run-01/
      │  │  │  ├─ Unprocessed functional files (*.nii)
      │  │  │  └─ Preprocessed functional files:
      │  │  │     • smoothed + normalized + realigned (e.g., swar*.nii)
      │  │  │     • unsmoothed + norm. + real. (e.g., war*.nii) <-- [Apply text filter] (2)
      │  │  └─ run-02/ ...
      │  └─ stat/       # First-level models (one folder per GLM)
      │     ├─ GLM-01/
      │     │  ├─ SPM.mat    <----------------------------------- [Selected SPM.mat file]
      │     │  └─ TMFC_denoise/  <--------------------------------------- [Output folder]
      │     └─ GLM-02/ ...
      └─ sub-02/ ...

.. raw:: latex

   \endgroup

.. raw:: latex

   \Needspace{29\baselineskip}

---------------------------------------------------------------------------

Example 2 — BIDS-like Folder Structure
--------------------------------------

1. Change the parent folder from ``project/derivatives/firstlevel-spm`` to
   ``project/derivatives/fmriprep``. Leave the ``FUNC`` subfolder unselected.
2. Apply a filter (e.g., ``*preproc*.nii``) that matches only the unsmoothed
   images in the selected analysis space.

.. raw:: latex

   \begingroup\fvset{fontsize=\small,baselinestretch=0.88}

.. code-block:: text

   project/  
   ├── sub-01/
   │   ├── ses-01/
   │   │   ├── anat/   
   │   │   │   └── *T1*.nii  
   │   │   └── func/         # Unprocessed functional files
   │   └── ses-02/ ...
   ├── sub-02/ ...
   └── derivatives/
       ├── fmriprep/   <---------- [Select parent folder (contains sub-*/ses-*/func)] (1)
       │   ├── sub-01/
       │   │   ├── ses-01/   
       │   │   │   └── func/ 
       │   │   │       └── Preprocessed functional files:
       │   │   │          • smoothed + normalized + realigned
       │   │   │          • unsmoothed + norm. + real. <---------- [Apply text filter] (2)
       │   │   └── ses-02/ ...
       │   └── sub-02/ ...
       └── firstlevel-spm/  <-- [Default GLM parent folder] (Needs to be changed!)
           ├── sub-01/   <------------------------------------- [Selected subject folder]
           │   ├── GLM-01/
           │   │   ├── SPM.mat   <------------------------------- [Selected SPM.mat file]
           │   │   └── TMFC_denoise/  <---------------------------------- [Output folder]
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
2. For the first subject, select ``func``.
3. Apply a filter for the unsmoothed images (e.g., ``war*.nii`` or ``wr*.nii``
   for the MNI-space images shown below).

.. raw:: latex

   \begingroup\fvset{fontsize=\small,baselinestretch=0.88}

.. code-block:: text

   project/
   ├─ rawdata/   # DICOM
   ├─ nifti/   <---------------- [Select parent folder (contains sub-*/func)] (1)
   │  ├─ sub-01/
   │  │  ├─ anat/  
   │  │  │  ├─ *T1*.nii 
   │  │  │  └─ *T1*.nii derivatives
   │  │  └─ func/    <----------- [Select the FUNC subfolder for the first subject] (2)
   │  │     ├─ sess-01/
   │  │     │  ├─ Unprocessed functional files (*.nii)
   │  │     │  └─ Preprocessed functional files (*.nii):
   │  │     │     • smoothed + normalized + realigned
   │  │     │     • unsmoothed + normalized + realigned  <----- [Apply text filter] (3)
   │  │     └─ sess-02/ ...
   │  └─ sub-02/ ...
   └─ firstlevel-spm/  <-- [Default GLM parent folder] (Needs to be changed!)
      ├─ sub-01/   <------------------------------------- [Selected subject folder]
      │  ├─ GLM-01/
      │  │  ├─ SPM.mat   <--------------------------------- [Selected SPM.mat file]
      │  │  └─ TMFC_denoise/   <----------------------------------- [Output folder]
      │  └─ GLM-02/ ...
      └─ sub-02/ ...

.. raw:: latex

   \endgroup
