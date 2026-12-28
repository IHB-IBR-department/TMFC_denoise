.. _masks:

Mask Generation
===============

If the user chooses to calculate tissue-based regressors and/or DVARS,
the ``TMFC_denoise`` GUI prompts them to define parameters for GM,
WM, CSF, and whole-brain (WB) masks.

Masks can be generated in either MNI or individual (native) space.

TMFC_denoise checks whether compatible final masks or existing SPM
segmentation outputs are available and reuses them whenever possible
to avoid unnecessary recomputation.

Only the final masks required by the selected denoising options
are generated.

.. figure:: _static/mask_parameters.PNG
   :align: center
   :width: 70%

   Mask generation GUI.

To open *Mask parameters* GUI independently of the main ``TMFC_denoise`` function, run::
    
    [options.GMmask.prob,   options.WMmask.prob,  options.CSFmask.prob, ...
     options.GMmask.dilate, options.WMmask.erode, options.CSFmask.erode] = tmfc_masks_GUI();

*Output:*

.. code-block:: matlab

    options.GMmask.prob = 0.95;   % Probability threshold for GM mask
    options.WMmask.prob = 0.99;   % Probability threshold for WM mask
    options.CSFmask.prob = 0.99;  % Probability threshold for CSF mask
    options.GMmask.dilate = 2;    % Number of dilation cycles for GM mask
    options.WMmask.erode = 3;     % Number of erosion cycles for WM mask
    options.CSFmask.erode = 2;    % Number of erosion cycles for CSF mask

----

The function ``tmfc_create_masks`` generates binary masks for GM
(for DVARS), WM/CSF (for aCompCor and Phys regressors), and the
whole brain (for GSR).

With the default mask parameters, the final masks and intermediate
outputs are stored in the following subfolders:

- **MNI space:**
  ``TMFC_denoise/[WM99e3]_[CSF99e2]_[GM95d2]/Masks``.
- **Individual (native) space:**
  ``TMFC_denoise/[Native]_[WM99e3]_[CSF99e2]_[GM95d2]/Masks``.

Folder names encode the selected probability thresholds and the
number of erosion (``e``) and dilation (``d``) cycles.

The final masks have the prefix ``rw_`` in MNI space and ``r_``
in individual space.

.. figure:: _static/mask_example.PNG
   :align: center
   :width: 100%
   
   Example of binary masks superimposed on the skull-stripped structural image for a single subject. (A) Masks in native space. (B) Masks in MNI space.

The function ``tmfc_create_masks`` is called automatically by the
main function ``TMFC_denoise`` if the user has selected the
corresponding options, or it can be run manually::

    masks = tmfc_create_masks(SPM_paths,subject_paths,anat_paths,func_paths,options);

To search automatically for existing SPM segmentation outputs in
the structural-image folders, use::

    masks = tmfc_create_masks(SPM_paths,subject_paths,anat_paths,func_paths,options,'auto');

The ``subject_paths`` argument specifies the subject folders used
to search for compatible masks generated for other GLMs.

The optional sixth argument specifies how existing segmentation
outputs are supplied (see below).

The analysis space is specified by ``options.space``:

- ``'MNI'`` (default).
- ``'Native'``.

*Output:*

.. list-table:: Masks variable
   :header-rows: 1
   :widths: 30 70

   * - **Field**
     - **Description**
   * - glm_paths (cell array)
     - Full paths to mask-specific subfolders containing updated GLMs.
   * - mask_paths (cell array)
     - Full paths to mask subfolders.
   * - WM (cell array)
     - Full paths to the final WM masks.
   * - CSF (cell array)
     - Full paths to the final CSF masks.
   * - GM (cell array)
     - Full paths to the final GM masks.
   * - WB (cell array)
     - Full paths to the final whole-brain (WB) masks.

The ``glm_paths`` and ``mask_paths`` fields are always returned.
The ``WM``, ``CSF``, ``GM``, and ``WB`` fields are returned only
when the corresponding masks are required by the selected
denoising options.

Step-by-Step Mask Creation
--------------------------

Masks are computed as follows:

 1) Segmentation of the T1-weighted structural image in native space.
    This step produces tissue-probability maps used to create
    individual binary masks (Ashburner & Friston, 2005).
    Existing SPM segmentation outputs can be reused instead of
    repeating segmentation. If suitable segmentation outputs are
    not available, TMFC_denoise performs segmentation and stores
    the outputs in the ``TMFC_denoise/Segment`` subfolder.
    These outputs can be reused to generate binary masks with
    different parameters without repeating segmentation.
 2) Calculation of the eroded WM mask in native space. The WM mask is obtained by applying a user-specified probability threshold (default: WMprob = 99%). The WM mask is then eroded several times (default: three cycles). One erosion cycle removes a one-voxel layer from the edge of the binary mask. 
 3) Calculation of the eroded CSF mask in native space. The CSF mask is obtained by applying a user-specified probability threshold (default: CSFprob = 99%). To exclude voxels adjacent to GM, a liberal GM mask (default: GMprob = 95%, two dilation cycles) is subtracted from the CSF mask. The CSF mask is then eroded (default: two cycles).
 4) Calculation of the GM mask in native space. The GM is obtained by applying a user-specified probability threshold (default: GMprob = 95%). This mask is used for DVARS calculation (Mascali et al., 2021) and is not dilated. 
 5) Calculation of the whole-brain binary mask in native space. This mask contains voxels with nonzero GM probability or with WM/CSF probabilities above the specified thresholds. The equation for the whole-brain binary mask:

    .. math::
    
       ((GM > 0) + (WM > WM_{prob}) + (CSF > CSF_{prob})) > 0

 6) Calculation of the skull-stripped structural image. This image is obtained by multiplying the bias-corrected structural image (mT1w) by a binary mask containing voxels with nonzero GM probability or WM/CSF probabilities above the thresholds. Equation for the skull-stripped structural image:

    .. math::

        mT1w \cdot \left( ((GM > 0) + (WM > WM_{prob}) + (CSF > CSF_{prob})) > 0 \right)

    If existing segmentation outputs are reused and the
    bias-corrected structural image is unavailable, the original
    structural image is used instead.

 7) Calculation of the final masks in the selected analysis space.

    **MNI space**

    The native-space tissue masks are normalized to MNI space using
    the forward deformation field (``y_*.nii``) and resliced to
    match the voxel grid of the functional images.

    Fourth-degree B-spline interpolation is used for normalization
    and reslicing. The final masks are binarized using a threshold
    of 0.5 after applying the relevant atlas-based constraints
    and the SPM analysis mask.

    Brainstem voxels are excluded from the WM mask using the
    Harvard-Oxford brainstem mask (Desikan et al., 2006; following
    Mascali et al., 2021).

    The CSF mask is restricted to the ventricles using the
    Automatic Lateral Ventricle delIneatioN (ALVIN) atlas
    (Kempton et al., 2011; following Muschelli et al., 2014
    and Mascali et al., 2021). Ventricular voxels are identified using an atlas threshold of 50.

    **Individual (native) space**

    The tissue masks remain in individual space and are resampled
    directly to the functional voxel grid using nearest-neighbour
    interpolation.

    The Harvard-Oxford brainstem mask and ALVIN ventricular atlas
    are transformed from MNI space to individual space using the
    inverse deformation field (``iy_*.nii``) and nearest-neighbour
    interpolation.

    The atlas masks are transformed directly to both the structural
    and functional voxel grids. The high-resolution anatomical
    masks are retained for quality control, whereas the masks on
    the functional voxel grid are used for signal extraction.

    If only the forward deformation field is available, the inverse
    deformation field is computed automatically and saved for reuse.

    Brainstem voxels are excluded from the WM mask, and the CSF
    mask is restricted to the ventricles in individual space.

    **Both analysis spaces**

    The final tissue masks are restricted to the SPM analysis mask
    (``mask.nii``) generated during estimation of the original GLM.

    The skull-stripped structural image is also resampled to the
    functional voxel grid for visualization.

    TMFC_denoise does not estimate a new coregistration transform
    between structural and functional images. Mask generation relies
    on existing spatial alignment, image affine matrices, and
    deformation fields.


Empty Masks and SPM Analysis Mask
---------------------------------

TMFC_denoise checks whether newly generated final masks are
non-empty. If a required mask is empty, an error is reported.

Depending on the affected tissue mask, more liberal tissue
probability thresholds or fewer erosion or GM dilation cycles
may be necessary.

All final masks are restricted to the SPM analysis mask
(``mask.nii``). Consequently, their spatial extent also depends
on the masking settings used during estimation of the
original GLM.

The default relative masking threshold in SPM is 0.8
(80% of the global mean signal). If the SPM analysis mask excludes relevant
brain regions, inspect the original functional images and
masking settings before modifying the threshold.

If the SPM masking threshold is changed, the original GLM
must be re-estimated before applying TMFC_denoise.


Reusing Existing Segmentation Outputs
-------------------------------------

TMFC_denoise supports automatic and manual reuse of existing
SPM segmentation outputs.

Automatic detection
~~~~~~~~~~~~~~~~~~~

To search for existing segmentation outputs in the folders
containing the selected structural images, run::

    masks = tmfc_create_masks(SPM_paths,subject_paths,anat_paths,func_paths,options,'auto');

The toolbox searches for files corresponding to the selected
structural image:

- ``c1*.nii``: GM tissue-probability map.
- ``c2*.nii``: WM tissue-probability map.
- ``c3*.nii``: CSF tissue-probability map.
- ``y_*.nii``: forward deformation field.
- ``iy_*.nii``: inverse deformation field (individual space).
- ``m*.nii``: bias-corrected structural image (optional).

The three tissue-probability maps and the required deformation
field must be available to reuse the existing segmentation:

- **MNI space:** forward deformation field.
- **Individual space:** inverse or forward deformation field.
  If only the forward field is available, the inverse field
  is computed automatically.

If the required files are unavailable, segmentation is performed
automatically unless suitable segmentation outputs already exist
in the ``TMFC_denoise/Segment`` subfolder.

Manual specification
~~~~~~~~~~~~~~~~~~~~

Alternatively, existing segmentation outputs can be specified
using a structure array::

    seg_paths(iSub).GM = '/path/to/c1T1.nii';
    seg_paths(iSub).WM = '/path/to/c2T1.nii';
    seg_paths(iSub).CSF = '/path/to/c3T1.nii';
    seg_paths(iSub).def = '/path/to/y_T1.nii';
    seg_paths(iSub).invdef = '/path/to/iy_T1.nii';
    seg_paths(iSub).m = '/path/to/mT1.nii';

The ``invdef`` field is optional when the forward deformation
field is available. The ``m`` field is also optional.

For individual-space analysis, the ``def`` field can be omitted
if a valid inverse deformation field is provided.

The structure array must contain one entry per subject, in the
same order as ``SPM_paths`` and ``anat_paths``.

To use the specified segmentation outputs, run::

    masks = tmfc_create_masks(SPM_paths,subject_paths,anat_paths,func_paths,options,seg_paths);

The same segmentation structure can also be passed as the ninth
input argument of the main ``TMFC_denoise`` function.

Reusing Existing Final Masks
----------------------------

TMFC_denoise checks whether the required final masks already
exist in the current GLM folder and reuses compatible masks.

By default, the toolbox also searches for compatible final masks
generated for other GLMs within the same subject folder.

For command-line usage, this behaviour is controlled by::

    options.reuse_existing_masks = 1;  % Default

Masks generated for other GLMs can be reused if:

- Their mask-folder name matches the requested analysis space
  and mask parameters.
- Their original SPM analysis mask has the same spatial geometry
  and voxel membership as the current GLM mask.
- The final tissue masks match the spatial geometry of the
  current GLM mask.
- The final tissue masks are non-empty and do not contain
  positive-valued voxels outside the current GLM mask.

Compatible masks are copied to the current GLM's mask folder.

If only some of the required masks are available, the missing
masks are generated separately.

If all required final masks are available, segmentation and
mask generation are skipped entirely.

To disable the search for masks generated for other GLMs, set::

    options.reuse_existing_masks = 0;

This setting does not disable the reuse of compatible masks
already present in the current GLM folder.

.. warning::

   If the anatomical images, segmentation outputs,
   spatial alignment, or preprocessing have changed, previously
   generated masks may no longer be appropriate. Remove outdated
   mask files before repeating the analysis.
