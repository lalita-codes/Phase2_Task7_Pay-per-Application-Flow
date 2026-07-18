"""
Logger Module

Purpose:
---------
Central logging system for Task 7.

Creates logs for:

1. Model experiments
2. Training process
3. Live demo execution


Logs provide proof that:
- model was executed
- metrics were generated
- demo flow worked


Edge cases handled:
-------------------
1. Missing log directory
2. Permission errors
3. Multiple executions
"""


import logging
from pathlib import Path



def create_logger(
        name,
        log_file
):

    """
    Creates reusable logger.

    Parameters:
    -----------
    name:
        Logger name

    log_file:
        Location where logs are saved


    Returns:
    --------
    logger object
    """

    try:

        log_path = Path(log_file)


        # Create logs folder automatically

        log_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )


        logger = logging.getLogger(name)


        logger.setLevel(
            logging.INFO
        )


        # Avoid duplicate handlers

        if not logger.handlers:


            file_handler = logging.FileHandler(
                log_path
            )


            formatter = logging.Formatter(
                "%(asctime)s - %(levelname)s - %(message)s"
            )


            file_handler.setFormatter(
                formatter
            )


            logger.addHandler(
                file_handler
            )


        return logger



    except Exception as error:

        print(
            f"Logger creation failed: {error}"
        )

        raise