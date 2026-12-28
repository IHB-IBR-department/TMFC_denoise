Prepare Your Data
=================

TMFC_denoise uses information from ``SPM.mat`` files to obtain paths to functional images and SPM binary masks. 

Original GLMs
-------------

The original model must be **estimated** (not only **specified**) in SPM12 or SPM25. 

.. important::

   Original models must include **six head motion regressors**
   for each session in the ``SPM.Sess.C`` structure.

The specified functional images must be **realigned** (smoothing is optional).

``TMFC_denoise`` supports two spatial configurations:

- **MNI space:** functional images must be normalized to MNI space.
- **Individual (native) space:** functional images remain in individual
  space and must be spatially aligned with the structural T1-weighted
  image if tissue-based denoising or DVARS calculation is required.

The selected analysis space must correspond to the space of the
functional images specified in the original GLM.

If you estimated first-level GLMs and later moved the GLM or functional-image folders to another location, 
you need to update the paths specified in the ``SPM.mat`` files (``SPM.xY.VY`` and ``SPM.swd`` fields).

To change paths in ``SPM.mat`` files using the GUI, enter the following command in the MATLAB window::

    tmfc_change_paths_GUI

If you use the TMFC toolbox GUI, click :menuselection:`Tools → Change paths`.
 
Select the subjects whose ``SPM.mat`` files you want to update. 
Enter the old path pattern (see ``SPM.swd`` field in the SPM.mat file) and the new path pattern:

.. figure:: _static/change_paths.PNG
   :align: center
   :width: 80%

   Change paths GUI.

To change paths in ``SPM.mat`` files from the command line, enter::

    tmfc_change_paths_GUI(SPM_paths, old_path, new_path)


Structural Images
-----------------

To calculate tissue-based regressors and/or DVARS, you need to create
tissue-specific binary masks.

These masks are generated from T1-weighted structural images.
Structural images must be in **native space**, regardless of the
space selected for denoising.

TMFC_denoise can reuse existing SPM segmentation outputs, including
GM, WM, and CSF tissue-probability maps and the required deformation
fields. If suitable segmentation outputs are not available,
segmentation can be performed automatically.

The spatial processing of tissue masks depends on the selected
analysis space:

- **MNI space:** tissue masks are transformed to MNI space using
  the forward deformation field (``y_*.nii``) and resliced to match
  the voxel grid of the functional images.
- **Individual (native) space:** tissue masks remain in individual
  space and are resliced to match the voxel grid of the functional
  images. The brainstem and ventricular atlas masks are transformed
  from MNI space to individual space using the inverse deformation
  field (``iy_*.nii``).

For denoising in MNI space, prior coregistration of structural
and functional images is not required, provided that both datasets
are correctly aligned in MNI space after normalization.

For denoising in individual space, structural and functional
images must be spatially aligned before running TMFC_denoise.

TMFC_denoise does not estimate a new coregistration transform
between structural and functional images. Mask generation relies
on existing spatial alignment, image affine matrices, and
deformation fields.

For further details, see :ref:`select-anat` and :ref:`masks`.

Structural images may be in ``*.img``/``*.hdr``, ``*.nii``, or ``*.nii.gz`` format. 

.. note::

   To automatically select structural images using the GUI, they must:

   - Have the same root folder and subfolder structure,
   - Share the same file format, and
   - Have a consistent name pattern (to be uniquely detected via a text filter, e.g., ``*T1*.nii*``).


Functional Images
-----------------

To calculate tissue-based regressors or DVARS, it is recommended
to extract tissue-specific signals from **unsmoothed** functional images.

Functional images must be **realigned** and preprocessed according
to the selected analysis space:

- **MNI space:** functional images must be normalized to MNI space.
- **Individual (native) space:** functional images must remain in
  individual space and be coregistered to the structural T1-weighted
  image.

The selected functional images must:

- Have the same number of scans as the original GLM.
- Follow the same temporal order and session structure as the
  functional images specified in the original GLM.
- Match the spatial geometry (image dimensions and voxel-to-world
  transformation) of the original GLM mask (``mask.nii``).

If your original model was specified for unsmoothed images,
simply press :menuselection:`Preserve functional image paths from the SPM.mat files`
during functional image selection.

If your model was specified for smoothed images, it is recommended
to provide paths to the corresponding unsmoothed images.

In principle, tissue-specific signals can be extracted from smoothed
images (e.g., if unsmoothed data are unavailable), but spatial
smoothing may reduce tissue specificity by mixing signals from
different tissue compartments.

The updated GLMs are specified and estimated using the functional
images listed in the original ``SPM.mat`` files, regardless of
whether smoothed or unsmoothed images are selected for tissue-based
signal extraction. 

Images can be either ``*.img``/``*.hdr`` (3D) or ``*.nii`` (3D/4D). The ``*.nii.gz`` format is not supported.

.. note::

   To automatically select functional images using the GUI, they must:

   - Have the same root folder and subfolder structure,
   - Share the same file format, and
   - Follow a consistent name pattern (to be uniquely detected via a text filter, e.g., ``*war*.nii``).
