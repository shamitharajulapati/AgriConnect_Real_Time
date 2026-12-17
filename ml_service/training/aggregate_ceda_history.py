"""Create state/day series and coverage counts from the CEDA download."""
import argparse
from pathlib import Path

import pandas as pd


HERE = Path(__file__).resolve().parent
DEFAULT_INPUT = HERE / 'data' / 'ceda_agmarknet_district_prices.csv'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=DEFAULT_INPUT)
    parser.add_argument('--output', type=Path,
                        default=HERE / 'data' / 'ceda_state_daily_prices.csv')
    parser.add_argument('--coverage', type=Path,
                        default=HERE / 'data' / 'ceda_history_coverage.csv')
    args = parser.parse_args()

    frame = pd.read_csv(args.input)
    frame['date'] = pd.to_datetime(frame['date'], errors='coerce').dt.date
    frame['modal_price'] = pd.to_numeric(frame['modal_price'], errors='coerce')
    frame = frame.dropna(subset=['date', 'state', 'app_crop', 'modal_price'])
    frame = frame[frame['modal_price'] > 0]
    grouped = (frame.groupby(['app_crop', 'state', 'date'], as_index=False)
               .agg(modal_price=('modal_price', 'mean'),
                    districts_reporting=('district_id', 'nunique')))
    grouped['source'] = 'CEDA Agmarknet district aggregate; mean across districts'
    grouped = grouped[['source', 'app_crop', 'state', 'date', 'modal_price',
                       'districts_reporting']]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    grouped.to_csv(args.output, index=False)

    coverage = (grouped.groupby(['app_crop', 'state'])
                .agg(observed_dates=('date', 'nunique'),
                     first_date=('date', 'min'), last_date=('date', 'max'))
                .reset_index())
    coverage['eligible_for_7_day_model'] = coverage['observed_dates'] >= 27
    coverage.to_csv(args.coverage, index=False)
    print(f'District rows read: {len(frame)}')
    print(f'State/day series: {len(grouped)} observations, {len(coverage)} crop/state pairs')
    print(f'Pairs with >=27 observed dates: {int(coverage.eligible_for_7_day_model.sum())}')
    print(f'Coverage: {args.coverage}')
    print(f'Training input: {args.output}')


if __name__ == '__main__':
    main()
