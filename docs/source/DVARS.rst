Quality Control: DVARS and FD-DVARS correlations
================================================

The ``tmfc_calculate_DVARS`` function calculates DVARS within the GM mask before and after noise regression. 
It is called automatically by the main function ``TMFC_denoise`` if the user has selected the corresponding option, or it can be run manually::

    [preDVARS,postDVARS] = tmfc_calculate_DVARS(FD,SPM_paths,options,masks,output_paths);

The outputs are saved in the following subfolders:

- **MNI space:** ``TMFC_denoise/[WM*e*]_[CSF*e*]_[GM*d*]``.
- **Individual (native) space:** ``TMFC_denoise/[Native]_[WM*e*]_[CSF*e*]_[GM*d*]``.

Generated files include:

 - ``DVARS_before_denoising.mat`` – contains DVARS time series for each session before noise regression, session-wise FD-DVARS and task-DVARS correlations, and mean/max FD-DVARS (and task-DVARS) correlation across sessions. 
 - ``DVARS_*.mat`` – contains the same information as the previous file, but after noise regression. Filenames encode the selected denoising options (e.g., ``DVARS_[24HMP]_[aCompCor50]_[rWLS].mat``).

DVARS is calculated separately for each session using voxels
within the GM mask in the selected analysis space.

Previously calculated DVARS results are reused when available.

Post-denoising DVARS is recalculated if the corresponding
updated GLM has been re-estimated and its ``GLM_batch.mat``
file is newer than the saved DVARS file.

.. warning::

   If the original GLM, GM mask, or input images have
   changed, remove outdated DVARS files before repeating the
   analysis.

----

The GUI window for DVARS time-series inspection, report generation, and QC plot visualization is opened with ``tmfc_plot_DVARS``. It is called automatically by the main function ``TMFC_denoise``.

.. figure:: _static/DVARS_plot.svg
   :align: center
   :width: 100%

   Graphical interface for DVARS time-series inspection. Example DVARS plot for a single subject. The FD-DVARS correlation was reduced from 0.69 to 0.03 after noise regression. Spikes in the DVARS time series during the first session, associated with high-motion events, were visibly diminished. At the group level, the mean FD-DVARS correlation was decreased toward zero. 

.. raw:: latex

   \begingroup\fvset{fontsize=\footnotesize,baselinestretch=0.90}

To open DVARS plot GUI manually run:

.. code-block:: matlab

   % Allows saving group FD-DVARS statistics only:
   tmfc_plot_DVARS(preDVARS,postDVARS,FD);

   % Allows saving group FD-DVARS statistics and TMFC denoise settings:
   tmfc_plot_DVARS(preDVARS,postDVARS,FD,options,SPM_paths,subject_paths,anat_paths,func_paths,masks);

.. raw:: latex

   \endgroup

Pressing the :menuselection:`Save` button stores individual subject FD and DVARS data, as well as group-wise DVARS statistics, in a single ``*.mat`` file:

.. list-table:: Group_FD_DVARS.mat file
   :header-rows: 1
   :widths: 44 56

   * - **Field**
     - **Description**
   * - denoising_settings (struct)
     - Selected TMFC_denoise settings:

       - **SPM_paths:** see :ref:`select-sub`
       - **subject_paths:** see :ref:`select-sub`
       - **options:** see :ref:`options`
       - **anat_paths:** see :ref:`select-anat`
       - **func_paths:** see :ref:`select-func`
       - **masks:** see :ref:`masks`

   * - FD (struct)
     - Individual FD data for all subjects (see :ref:`FD`).
   * - group_mean_post_FD_DVARS_corr
     - Group mean FD-DVARS correlation after denoising.
   * - group_mean_pre_FD_DVARS_corr
     - Group mean FD-DVARS correlation before denoising.
   * - group_SD_post_FD_DVARS_corr
     - Group SD of FD-DVARS correlation after denoising.
   * - group_SD_pre_FD_DVARS_corr
     - Group SD of FD-DVARS correlation before denoising.
   * - postDVARS (struct)
     - DVARS data for each subject (after denoising).

       - **Sess:** Includes DVARS time series, FD-DVARS and task-DVARS correlations for each session. 
       - **Mean_FD_DVARS_corr:** Mean FD-DVARS correlation across sessions. 
       - **Max_FD_DVARS_corr:** FD-DVARS correlation with the largest absolute value across sessions (original sign retained).
       - **taskDVARS_corr_mean:** Mean task-DVARS correlation across sessions. 
       - **taskDVARS_corr_maxabs:** Maximum abs(task-DVARS correlation) across sessions. 
       - **taskDVARS_corr_maxabs_name:** Name of the corresponding task condition.

   * - preDVARS (struct)
     - DVARS data for each subject (before denoising).

       - **Sess:** Includes DVARS time series, FD-DVARS and task-DVARS correlations for each session. 
       - **Mean_FD_DVARS_corr:** Mean FD-DVARS correlation across sessions. 
       - **Max_FD_DVARS_corr:** FD-DVARS correlation with the largest absolute value across sessions (original sign retained).
       - **taskDVARS_corr_mean:** Mean task-DVARS correlation across sessions. 
       - **taskDVARS_corr_maxabs:** Maximum abs(task-DVARS correlation) across sessions. 
       - **taskDVARS_corr_maxabs_name:** Name of the corresponding task condition.       

These values can be reported as quality-control measures
to characterize the effects of noise regression.

A reduction in motion-related DVARS spikes and FD-DVARS
correlations toward zero indicates reduced coupling between
head motion and temporal signal variability.

However, these measures alone do not establish the effectiveness
of denoising for task activation or functional connectivity
analyses.

For a discussion and empirical benchmarking of denoising
strategies for task-modulated functional connectivity,
see `Masharipov et al. (2026) <https://doi.org/10.1162/netn.a.605>`_.

Report and QC controls
----------------------

Pressing the :menuselection:`Report` button opens a text report that summarizes the selected denoising strategy, mask parameters, motion statistics, FD-DVARS correlations, task-FD and task-DVARS correlations, and the number of nuisance regressors. The report can be copied from the GUI or saved as a \*.txt file.

Pressing the :menuselection:`QC plots` button opens additional QC figures, including subject-level FD-DVARS plots, group-level FD-DVARS summaries, motion summaries, and task-correlation summaries. These figures can be saved manually from the MATLAB figure window.

For non-interactive command-line execution, DVARS can be
calculated without opening the inspection GUI by setting::

    options.headless = 1;

The saved subject-level DVARS files can be inspected later
using ``tmfc_plot_DVARS``.

Example report
--------------

Use the full call to ``tmfc_plot_DVARS`` shown above to make the report
available. The three-argument call omits the denoising settings and paths
needed to create it.

The complete Short report below comes from Supplementary Text S1 of
`Masharipov et al. (2026) <https://doi.org/10.1162/netn.a.605>`_.
It was generated by **TMFC_denoise v1.5.0** for 85 subjects using
24HMP and aCompCor. The wording and fields may differ in v1.6.0.

.. pull-quote::

   Denoising was performed using TMFC_denoise v1.5.0. The selected denoising strategy included 24 head motion regressors, consisting of six head motion parameters (HMP), their temporal derivatives, six squared HMP, and six squared temporal derivatives. Anatomical component-based noise correction (aCompCor) was applied using 5 white matter (WM) and 5 cerebrospinal fluid (CSF) principal components per run/session. These components explained on average 6.0% of WM variance and 43.4% of CSF variance. Before principal component extraction, WM and CSF signals were pre-orthogonalized with respect to HMP and high-pass filter regressors. The gray matter (GM) mask used for derivative of root mean square variance over voxels (DVARS) calculation was created by thresholding the GM probability map at 0.95. WM and CSF masks used for tissue-based nuisance regression were thresholded at 0.99 and 0.95, respectively, and eroded by 3 and 1 cycles. To reduce GM contamination in the CSF mask, the GM mask was dilated by 2 cycles and subtracted from the CSF mask. The mean FD across subjects was 0.26 mm (SD = 0.15), and 2.9% of scans exceeded FD > 0.90 mm on average (SD = 5.1%). The mean FD-DVARS correlation changed from 0.55 before denoising to 0.15 after denoising. The mean absolute task-FD correlation across subjects was 0.04 (SD = 0.01), and the mean maximum absolute task-FD correlation was 0.14 (SD = 0.07). After denoising, the mean absolute task-DVARS correlation was 0.04 (SD = 0.01), and the mean maximum absolute task-DVARS correlation was 0.15 (SD = 0.05). TMFC_denoise generated 28 additional nuisance regressors per run/session (56 per subject across 2 runs/sessions).

In this example, the original model already contained six motion parameters. The 18
additional motion columns and 10 tissue components therefore contributed
28 new regressors per session.

.. only:: html

   :download:`Download the complete example report, including the extended report (TXT) <examples/TMFC_denoise_S1_v1.5.0.txt>`

.. raw:: latex

   \clearpage

Reading the QC plots
--------------------

:menuselection:`QC plots` opens six MATLAB figures. The three examples
below show **empirical data from 85 participants**, each with two runs.
The plots come from a separate analysis using 24HMP and aCompCor
(5 WM and 5 CSF components per run, with pre-orthogonalization).
The published report above gives rounded values for comparison.

Group FD-DVARS
^^^^^^^^^^^^^^

The Before values are computed before any nuisance regression, even
when the original GLM includes six motion parameters. Each grey line connects
one subject's before and after values, each averaged over the two runs. The black line connects the group means. The right panel shows the
same subjects as points over the median and interquartile range.
The correlations retain their sign. Check how far each value is from
zero, since a change to a strongly negative value can also indicate coupling.

.. figure:: _static/qc_group.svg
   :width: 100%
   :align: center
   :alt: Paired FD-DVARS correlations with group means and matching before and after boxplots.

   Empirical group mean FD-DVARS correlation fell from 0.553 to 0.150
   (85 participants). Only the Before values appear
   if post-denoising DVARS is unavailable.

.. raw:: latex

   \Needspace{26\baselineskip}

Motion summary (boxplots)
^^^^^^^^^^^^^^^^^^^^^^^^^

The panels show mean FD, maximum FD, and the percentage of scans above
the FD threshold for each subject. Mean FD gives each run equal weight.
For the percentage, the toolbox
counts scans across all runs and uses a strict greater-than comparison.
It uses ``options.spikeregFDthr`` when available and 0.5 mm otherwise.
Flagged scans are not necessarily removed.

.. figure:: _static/qc_motion.svg
   :width: 100%
   :align: center
   :alt: Three distributions of mean FD, maximum FD and percentage of scans above 0.90 mm.

   Empirical motion summaries for 85 participants. Each blue point represents
   one participant. The right panel uses FD > 0.90 mm.

.. raw:: latex

   \Needspace{34\baselineskip}

Task correlations (boxplots)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The top row relates task regressors to FD. The bottom row relates them
to DVARS **after denoising** when available, otherwise **before denoising**.
For each subject, the function pools finite correlations across task
regressors and runs, then computes their mean absolute value (left) and
maximum absolute value (right). These magnitudes do not preserve sign.

.. figure:: _static/qc_task.svg
   :width: 97%
   :align: center
   :alt: Subject distributions of mean and maximum absolute task-FD and task-DVARS correlations.

   Empirical task correlations for 85 participants. Each summary uses
   24 to 30 finite coefficients across the two runs, including the task
   regressors for all three basis functions.

The other three windows show the selected subject's FD and DVARS time
series, motion summaries by subject, and task correlations by subject.
Use them to identify which subjects or runs warrant closer inspection.
