#!/usr/bin/env ruby

require_relative "advent_io"
require_relative "langs"

def as_int(s)
  s.to_i.to_s == s ? s.to_i : nil
end

def parse_args
  args, opts = AdventIo.parse_cli

  year = as_int(args[0])
  day = as_int(args[1])
  level = as_int(args[2])
  submit = opts[:submit]

  current_year = Time.now.year
  raise "Invalid year: #{year.inspect}" if (2015..current_year).exclude?(year)
  raise "Invalid day: #{day.inspect}" if (1..25).exclude?(day)
  raise "Invalid level: #{level.inspect}" if (1..2).exclude?(level)

  {year:, day:, level:, submit:}
rescue => e
  warn("Usage: meta/run.rb <year> <day> <level> [--submit]")
  warn("  Error: #{e.message}")
  exit(1)
end

year, day, level, submit = parse_args.values_at(:year, :day, :level, :submit)

src_file, lang = AdventIo.src_file(year:, day:)

begin
  input_path = AdventIo.ensure_input_path(year:, day:)
  result = Langs.send(lang, src_file, input_path, level)
  if submit
    AdventIo.submit_answer(
      result.dig(:answer),
      year:,
      day:,
      level:,
      program_duration_ms: result.dig(:program_duration_ms),
      inner_duration_ms: result.dig(:inner_duration_ms)
    )
  else
    puts(JSON.pretty_generate(result))
  end

rescue Langs::LangError => err
  warn("> #{lang} error: #{err.message}")
  exit(1)
end
