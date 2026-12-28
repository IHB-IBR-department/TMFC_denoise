FAQ
===

If your question is not covered here, please refer to the  
`GitHub Issues page <https://github.com/IHB-IBR-department/TMFC_denoise/issues>`_  
or contact the developer directly at: masharipov@ihb.spb.ru

---

**Q1. I only want to calculate motion metrics (FD and DVARS). Is that possible?**  
Yes. In *Denoising options*, set all denoising options to ``none`` and select ``6HMP`` for head motion.  
This will compute FD and FD-DVARS correlations (if DVARS calculation is enabled) without adding regressors to the model.

---

**Q2. Can TMFC_denoise be used for resting-state fMRI?**  
Yes. While optimized for task-based analyses, TMFC_denoise can also denoise resting-state data organized in SPM format.  
Simply skip task regressors in your GLM.

---

**Q3. What if I have data preprocessed with fMRIPrep, HCP, or FSL?**  
TMFC_denoise is compatible with GLMs created in SPM using externally preprocessed data.  
Adjust the order of motion regressors (``translation_idx`` and ``rotation_idx``) and rotation units (``deg`` or ``rad``) in the *Denoising options* window accordingly (see :ref:`options`).
Ensure that the functional images and the original SPM analysis mask
are in the same analysis space (MNI or individual space).

---

**Q4. Does TMFC_denoise work only with the TMFC toolbox?**
No. TMFC_denoise can also be used for task-activation analyses or other purposes independently of the TMFC toolbox (see :ref:`overview`).

TMFC_denoise and the TMFC toolbox use separate project files and
autosaves. These files are not interchangeable. To perform
functional connectivity analyses after denoising, select the
updated ``SPM.mat`` files in the TMFC toolbox.

---

**Q5. How can I resume a partially finished run?**
When using the GUI, ``TMFC_denoise`` automatically saves the analysis setup after key configuration steps. To restore it, select **Load saved analysis** at startup and open the corresponding autosave file. Previously selected files and settings will be restored, allowing you to continue configuring the analysis.
Previously generated outputs, such as segmentation files, masks,
noise regressors, estimated GLMs, and DVARS results, can also be
reused to avoid unnecessary recomputation.

---

**Q6. Do I need to recompute masks or regressors each time I change options?**  
No. Compatible segmentation files, masks, HMP expansions, and
tissue-based regressors are reused automatically.

Masks can also be reused across different GLMs of the same subject
when the mask parameters and SPM analysis masks match
(see :ref:`masks`).

Pre-orthogonalized aCompCor regressors are stored separately
for each head-motion expansion.

---

**Q7. My GLM already contains nuisance regressors (except motion parameters).**  
That’s fine. Check the indices of motion regressors in ``SPM.Sess.C`` and specify them in *Denoising options*.  
All existing regressors from the original model will be preserved in the updated GLM.

---

**Q8. My model includes time/dispersion derivatives and parametric modulators.**  
No problem — these regressors will remain in the updated model after denoising.

---

**Q9. I don’t have unsmoothed preprocessed functional images. Can I still run TMFC_denoise?**  
Yes, although using unsmoothed images for tissue-based regressors is recommended.  
Smoothed data can still be used, but gray matter contamination may reduce the specificity of WM/CSF regressors.
This effect is minimized by erosion of WM and CSF masks.

---

**Q10. My sessions were concatenated using ``spm_fmri_concatenate``. Can I use TMFC_denoise?**  
Yes. TMFC_denoise fully supports concatenated multi-session models created with ``spm_fmri_concatenate``.

---

**Q11. My model was already estimated with rWLS. Should I select the rWLS option again?**  
You should use models estimated without rWLS (``none``, ``AR(1)``, or ``FAST``).  
If your model was previously estimated with rWLS but you do *not* select the rWLS option, the updated model will default to AR(1).  
To apply rWLS again, enable the rWLS option explicitly.

---

**Q12. My eroded WM/CSF mask contains only a few voxels. Is that acceptable?**  
Consider using a more liberal probability threshold and reducing the number of erosion cycles.  
You may also decrease the number of GM dilation cycles, since the GM mask is subtracted from the CSF mask.

---

**Q13. Can I use functional images in native space?**  
Yes. TMFC_denoise supports both MNI and individual (native) space,
including tissue-based regressors and DVARS calculation.

Select the appropriate analysis space in the GUI or specify
``options.space = 'Native'`` for command-line usage.

For native-space analyses, the structural and functional images
must already be spatially aligned (see :ref:`masks`).

---

**Q14. What are the best denoising options for gPPI and BSC analyses?**  
There is no universally optimal denoising strategy for gPPI or BSC.

For practical recommendations and empirical benchmarking of
denoising strategies for task-modulated functional connectivity,
see `Masharipov et al. (2026) <https://doi.org/10.1162/netn.a.605>`_.

FD-DVARS correlations can be used for quality control but should
not be the sole criterion for selecting a denoising strategy.

---

**Q15. Can I use noise regressors from TMFC_denoise in other software?**  
Yes. All generated nuisance regressors are saved in the subject’s ``TMFC_denoise`` subfolder and can be used in other analysis frameworks.

---
