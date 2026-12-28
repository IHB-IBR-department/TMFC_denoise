Tissue-based nuisance regressors
================================

The ``tmfc_physioreg`` function calculates tissue-based nuisance regressors. 
It is called automatically by the main function TMFC_denoise if the user has selected the corresponding options, or it can be run manually::

    tmfc_physioreg(SPM_paths,subject_paths,func_paths,masks,options);

The outputs are saved in the following subfolders:

- **MNI space:** ``TMFC_denoise/[WM*e*]_[CSF*e*]_[GM*d*]``.
- **Individual (native) space:** ``TMFC_denoise/[Native]_[WM*e*]_[CSF*e*]_[GM*d*]``.

Folder names encode the selected mask parameters (see :ref:`masks`):

 - ``WM*e*`` — probability threshold and number of erosion cycles.
 - ``CSF*e*`` — threshold and number of erosion cycles. 
 - ``GM*d*`` — threshold and number of dilation cycles.

Generated files include (depending on user-selected options, see :ref:`options`):

 - ``2Phys.mat``, ``4Phys.mat``, ``8Phys.mat`` — WM/CSF signals.
 - ``GSR.mat``, ``2GSR.mat``, ``4GSR.mat`` — whole-brain signals.
 - ``[aCompCor_*WM_*CSF].mat``: a fixed number of WM and CSF
   principal components (PCs). These files also include information
   on the variance explained by WM/CSF PCs per session and the
   mean variance explained across sessions.
 - ``[aCompCor50].mat``: a variable number of PCs explaining 50%
   of WM/CSF signal variance. This file also reports the mean
   and total number of PCs for WM and CSF across sessions.

.. note::

   When pre-orthogonalization of WM and CSF signals is
   enabled before PC extraction, the output filename also encodes
   the selected head-motion expansion (6HMP, 12HMP, or 24HMP).

   Examples:

   - ``[aCompCor50_Ort_6HMP].mat``
   - ``[aCompCor50_Ort_12HMP].mat``
   - ``[aCompCor50_Ort_24HMP].mat``
   - ``[aCompCor_5WM_5CSF_Ort_24HMP].mat``

   This prevents the reuse of pre-orthogonalized aCompCor regressors
   generated using a different head-motion expansion.
